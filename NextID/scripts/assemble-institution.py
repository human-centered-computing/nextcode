#!/usr/bin/env python3
"""Assemble a credential-free institution image context from NextConfig/NextID only."""
import json,sys,shutil,hashlib
from pathlib import Path
source=Path(sys.argv[1]).resolve();out=Path(sys.argv[2]).resolve()
def read(path,default):
 p=source/path
 return json.loads(p.read_text()) if p.exists() else default
def merged_named(first,second,key):
 result={x[key]:dict(x) for x in first}
 for item in second:
  name=item[key];base=result.get(name,{})
  for k,v in item.items():
   if k in ['realmRoles','redirectUris','webOrigins']:
    base[k]=list(dict.fromkeys(base.get(k,[])+v))
   elif k=='subGroups':base[k]=merged_named(base.get(k,[]),v,'name')
   elif k=='protocolMappers':base[k]=merged_named(base.get(k,[]),v,'name')
   elif k in ['clientRoles','attributes']:
    base[k]={**base.get(k,{}),**v}
   else:base[k]=v
  result[name]=base
 return list(result.values())
realm=read(Path('realm-config/local-realm.json'),{})
assert realm.get('realm'), 'Missing institution realm name'
legacy=read(Path('realm-config/legacy-definition.json'),{})
policy=read(Path('roles-and-groups/policy.json'),{})
model=read(Path('realm-config/access-model.json'),{})
settings=read(Path('realm-config/realm-settings.json'),{})
# Build public config only; no users, secrets or external source paths are read.
clients=merged_named(legacy.get('clients',[]),model.get('clients',[]),'clientId')
clients=merged_named(clients,realm.get('clients',[]),'clientId')
roles={'realm':merged_named(policy.get('roles',{}).get('realm',[]),model.get('roles',{}).get('realm',[]),'name'),'client':{}}
for src in [policy.get('roles',{}),model.get('roles',{})]:
 for client,defs in src.get('client',{}).items():roles['client'][client]=merged_named(roles['client'].get(client,[]),defs,'name')
groups=merged_named(policy.get('groups',[]),model.get('groups',[]),'name')
accounts=read(Path('roles-and-groups/service-accounts.json'),{})
service_users=[{'username':'service-account-'+client,'enabled':True,'serviceAccountClientId':client,'clientRoles':mapping} for client,mapping in accounts.items()]
for client in clients:
 if client['clientId'] in accounts:
  client['defaultClientScopes']=list(dict.fromkeys(client.get('defaultClientScopes',[])+['basic','roles','service_account','kc-admin-api']))
realm.update(settings);realm.update(clients=clients,roles=roles,groups=groups,users=service_users,clientScopes=read(Path('realm-config/client-scopes.json'),[]))
def check(obj):
 if isinstance(obj,dict):
  for k,v in obj.items():
   assert k not in ['secret','credentials','smtpServer','identityProviders','components'], 'Secret-bearing configuration is not allowed in image: '+k
   check(v)
 elif isinstance(obj,list):
  for v in obj:check(v)
check(realm)
out.mkdir(parents=True,exist_ok=True)
(out/'realm').mkdir(exist_ok=True)
(out/'realm'/(realm['realm']+'-realm.json')).write_text(json.dumps(realm,ensure_ascii=False,indent=2)+'\n')
shutil.copytree(source/'themes/nextid',out/'themes/nextid',dirs_exist_ok=True)
h=hashlib.sha256()
for p in sorted(out.rglob('*')):
 if p.is_file() and p.name!='configuration-source.json':h.update(str(p.relative_to(out)).encode());h.update(p.read_bytes())
(out/'configuration-source.json').write_text(json.dumps({'repository':'human-centered-computing/nextconfig','path':'harran.edu.tr/NextID','configurationSha256':h.hexdigest()},indent=2)+'\n')
print('Institution context assembled:',realm['realm'],len(clients),'clients;',len(roles['realm']),'realm roles; no human users or credentials.')
