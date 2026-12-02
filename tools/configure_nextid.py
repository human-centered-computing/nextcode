#!/usr/bin/env python3
"""Approved local NextID client and muratdelen-only NextCode administrator mapping."""
import argparse,json,subprocess,urllib.error,urllib.parse,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
HTTP=urllib.request.build_opener(urllib.request.ProxyHandler({}))
def request(method,url,data=None,token=None,form=False):
 h={'Content-Type':'application/x-www-form-urlencoded' if form else 'application/json'}
 if token:h['Authorization']='Bearer '+token
 b=(urllib.parse.urlencode(data).encode() if form else json.dumps(data).encode()) if data is not None else None
 with HTTP.open(urllib.request.Request(url,data=b,headers=h,method=method),timeout=30) as r:
  raw=r.read();return json.loads(raw) if raw else None
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--config-root',type=Path,required=True);a=p.parse_args();inst=a.config_root.resolve()/'harran.edu.tr'
 private=dict(l.split('=',1) for l in (inst/'NextID/deployment/.runtime/nextid.env').read_text().splitlines() if '=' in l)
 realm=json.loads((inst/'NextID/bootstrap/first-run.json').read_text())['realm'];base='http://127.0.0.1:8180';issuer='https://nextid.harran.edu.tr/realms/'+realm
 auth=request('POST',base+'/realms/master/protocol/openid-connect/token',{'grant_type':'password','client_id':'admin-cli','username':private['NEXTID_BOOTSTRAP_ADMIN_USERNAME'],'password':private['NEXTID_BOOTSTRAP_ADMIN_PASSWORD']},form=True)
 def api(method,path,data=None):return request(method,base+'/admin/realms/'+realm+path,data,auth['access_token'])
 try:
  users=api('GET','/users?exact=true&username=muratdelen')
  if len(users)!=1:raise ValueError('Expected exactly one existing muratdelen identity')
  user=users[0]
  try:role=api('GET','/roles/NEXTCODE_SUPERADMIN')
  except urllib.error.HTTPError as e:
   if e.code!=404:raise
   api('POST','/roles',{'name':'NEXTCODE_SUPERADMIN','description':'Explicit institution-approved NextCode administrator'});role=api('GET','/roles/NEXTCODE_SUPERADMIN')
  api('POST','/users/'+user['id']+'/role-mappings/realm',[role])
  definition={'clientId':'nextcode-web','name':'NextCode','enabled':True,'protocol':'openid-connect','publicClient':False,'standardFlowEnabled':True,'directAccessGrantsEnabled':False,'serviceAccountsEnabled':False,'redirectUris':['https://nextlife.harran.edu.tr/nextcode/user/oauth2/NextID/callback'],'webOrigins':['https://nextlife.harran.edu.tr'],'rootUrl':'https://nextlife.harran.edu.tr/nextcode/','baseUrl':'https://nextlife.harran.edu.tr/nextcode/'}
  clients=api('GET','/clients?clientId=nextcode-web')
  if not clients:api('POST','/clients',definition);clients=api('GET','/clients?clientId=nextcode-web')
  if len(clients)!=1:raise ValueError('Expected one NextCode client')
  client=api('GET','/clients/'+clients[0]['id']);client.update(definition);api('PUT','/clients/'+client['id'],client)
  mappers=[{'name':'NextCode username','protocol':'openid-connect','protocolMapper':'oidc-usermodel-property-mapper','config':{'user.attribute':'username','claim.name':'nickname','jsonType.label':'String','id.token.claim':'true','access.token.claim':'true','userinfo.token.claim':'true'}},{'name':'NextCode administrator roles','protocol':'openid-connect','protocolMapper':'oidc-usermodel-realm-role-mapper','config':{'claim.name':'nextcode_roles','jsonType.label':'String','multivalued':'true','id.token.claim':'true','access.token.claim':'true','userinfo.token.claim':'true'}}]
  existing=api('GET','/clients/'+client['id']+'/protocol-mappers/models')
  for mapper in mappers:
   old=next((m for m in existing if m['name']==mapper['name']),None);path='/clients/'+client['id']+'/protocol-mappers/models'
   if old:mapper['id']=old['id'];api('PUT',path+'/'+old['id'],mapper)
   else:api('POST',path,mapper)
  secret=api('GET','/clients/'+client['id']+'/client-secret')['value']
  def cli(*args):
   r=subprocess.run(['docker','compose','-f','compose.yaml','-f','compose.nextlife.yaml','exec','-T','forgejo','forgejo','admin','auth',*args],cwd=ROOT,capture_output=True,text=True,timeout=45)
   if r.returncode:raise ValueError('Forgejo source configuration failed; secrets withheld')
   return r.stdout
  sources=cli('list');source=next((line.split()[0] for line in sources.splitlines() if 'NextID' in line),None)
  options=['--name','NextID','--provider','openidConnect','--key','nextcode-web','--secret',secret,'--auto-discover-url',issuer+'/.well-known/openid-configuration','--scopes','openid profile email','--group-claim-name','nextcode_roles','--admin-group','NEXTCODE_SUPERADMIN','--group-team-map',json.dumps({'NEXTCODE_SUPERADMIN':{'human-centered-computing':['Owners']}})]
  if source:cli('update-oauth','--id',source,*options)
  else:cli('add-oauth',*options)
  roles=api('GET','/users/'+user['id']+'/role-mappings/realm/composite');assert any(r['name']=='NEXTCODE_SUPERADMIN' for r in roles)
  print(json.dumps({'user':'muratdelen','nextcodeAdministratorRole':'verified','nextidClient':'nextcode-web','authenticationSource':'NextID','passwordAndMfa':'unchanged'}))
 finally:request('POST',base+'/realms/master/protocol/openid-connect/logout',{'client_id':'admin-cli','refresh_token':auth['refresh_token']},form=True)
if __name__=='__main__':
 try:main()
 except Exception:raise SystemExit('NextCode identity configuration failed; credentials and private responses were not printed.')
