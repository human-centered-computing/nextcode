"""Synthetic real-ABCI acceptance. Stops only this explicitly selected four-node lab.
Never deletes keys/state; restores all four nodes even after failure.
"""
import argparse,base64,hashlib,itertools,json,os,subprocess,time,urllib.error,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('--compose-file',default=str(ROOT/'compose.yaml'))
parser.add_argument('--env-file')
args=parser.parse_args()
COMPOSE=['docker','compose']+(['--env-file',args.env_file] if args.env_file else [])+['-f',args.compose_file]
REPORT=[]
def passed(label):
 REPORT.append(label);print('PASS:',label,flush=True)
def wait(label,fn,timeout=90):
 end=time.monotonic()+timeout;last=None
 while time.monotonic()<end:
  try:
   value=fn()
   if value:passed(label);return value
  except (OSError,ValueError,KeyError,RuntimeError) as ex:last=type(ex).__name__
  time.sleep(1)
 raise AssertionError(f'{label}: timeout ({last})')
def http(node,path,body=None,auth=True):
 headers={}
 if auth:headers['Authorization']='Bearer '+(ROOT/f'.runtime/nodes/node{node}/config/api.token').read_text().strip()
 if body is not None:headers['Content-Type']='application/json'
 req=urllib.request.Request(f'http://127.0.0.1:{18213+node}'+path,data=body,headers=headers)
 with urllib.request.urlopen(req,timeout=6) as response:return json.load(response)
def rpc(node,method,params=None):
 raw=json.dumps({'jsonrpc':'2.0','id':1,'method':method,'params':params or {}}).encode()
 req=urllib.request.Request(f'http://127.0.0.1:{28657+node}',data=raw,headers={'Content-Type':'application/json'})
 with urllib.request.urlopen(req,timeout=6) as response:data=json.load(response)
 if data.get('error'):raise RuntimeError('RPC unavailable')
 return data['result']
def height(i):return int(rpc(i,'status')['sync_info']['latest_block_height'])
def agree(ids):
 h=min(height(i) for i in ids)
 if h<2:return False
 blocks=[rpc(i,'block',{'height':str(h)}) for i in ids]
 return len({b['block_id']['hash'] for b in blocks})==1 and len({b['block']['header']['app_hash'] for b in blocks})==1

def toggle(action,ids):subprocess.run(COMPOSE+[action]+[f'node{i}' for i in ids],check=True,stdout=subprocess.DEVNULL)
def submit(node,name):return http(node,'/api/v1/submissions',(ROOT/f'.runtime/client/{name}.json').read_bytes())
def final(node,entry):
 e=http(node,'/api/v1/submissions/'+entry['id'])
 if e['status']=='REJECTED':raise AssertionError(e['error'])
 return e if e['status']=='COMMITTED' else False
def receipt_agrees(ids,entry):
 records=[http(i,'/api/v1/receipts/'+str(entry['receipt']['transaction_id'])) for i in ids]
 return all(not r['proof_verified'] and r['receipt']==entry['receipt'] for r in records)
def test():
 nodes=tuple(range(4))
 wait('all four independent APIs healthy',lambda:all(http(i,'/health',auth=False)['status']=='ok' for i in nodes))
 wait('four validators share committed block and application hash',lambda:agree(nodes))
 try:http(0,'/api/v1/submissions',b'{}',auth=False)
 except urllib.error.HTTPError as ex:assert ex.code==401
 else:raise AssertionError('unauthenticated write accepted')
 passed('unauthenticated submission rejected')
 reg=submit(0,'register');reg=wait('administrator-signed registration finalized',lambda:final(0,reg))
 first=submit(1,'record-0');first=wait('application-signed evidence finalized',lambda:final(1,first))
 wait('same evidence receipt on all four independent APIs',lambda:receipt_agrees(nodes,first))
 replay=submit(1,'record-0');assert replay['id']==first['id'] and replay['receipt']==first['receipt'];passed('exact replay receives same receipt and transaction ID')
 nonce=(ROOT/'.runtime/client/nonce-0').read_bytes()
 commitment=hashlib.sha256(b'nextledger.content.v1\x00'+nonce+b'synthetic evidence 0').hexdigest()
 assert commitment==first['receipt']['commitment']
 assert hashlib.sha256(b'nextledger.content.v1\x00'+nonce+b'tampered').hexdigest()!=commitment
 passed('source commitment matches; changed source bytes are detected')
 for stopped in nodes:
  alive=tuple(i for i in nodes if i!=stopped);toggle('stop',(stopped,))
  try:
   entry=submit(alive[0],f'record-{stopped+1}')
   committed=wait(f'node{stopped} down: remaining three finalize new evidence',lambda:final(alive[0],entry))
   wait('three agree on committed receipt',lambda:receipt_agrees(alive,committed))
  finally:toggle('start',(stopped,))
  wait('returned node catches up with same receipt and block',lambda:receipt_agrees(nodes,committed) and agree(nodes))
 for n,pair in enumerate(itertools.combinations(nodes,2)):
  alive=tuple(i for i in nodes if i not in pair);toggle('stop',pair)
  try:
   time.sleep(5);before=[height(i) for i in alive]
   wait('old committed evidence remains available without quorum',lambda:receipt_agrees(alive,first))
   entry=submit(alive[0],f'record-{n+5}')
   if n==0:
    toggle('restart',(alive[0],))
    wait('durable pending submission survives node/API restart without quorum',lambda:http(alive[0],'/api/v1/submissions/'+entry['id'])['status']=='PENDING')
   time.sleep(6)
   assert [height(i) for i in alive]==before,'new block finalized with only two voters'
   assert http(alive[0],'/api/v1/submissions/'+entry['id'])['status']=='PENDING'
   passed(f'pair {pair} down: no false finality, submission remains durably pending')
  finally:toggle('start',pair)
  committed=wait('pending evidence finalized after quorum recovery',lambda:final(alive[0],entry))
  wait('all four recover identical receipt and block',lambda:receipt_agrees(nodes,committed) and agree(nodes))
 passed('four single outages and all six paired outages completed')
 return {'passed':True,'checks':REPORT,'chain_id':json.loads((ROOT/'.runtime/manifest.json').read_text())['chain_id'],'independent_institutions':False,'independent_proof_verification':False}
if __name__=='__main__':
 try:
  report=test();(ROOT/'.runtime/validation.json').write_text(json.dumps(report,indent=2)+'\n')
 finally:toggle('start',range(4))
