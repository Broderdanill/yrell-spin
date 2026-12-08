#!/usr/bin/env python3
from pathlib import Path
from zipfile import ZipFile
import sys, io, os, json
p=Path(sys.argv[1]);kind=sys.argv[2];version=sys.argv[3]
expected='com.yrell.spin.lib' if kind=='library' else 'com.yrell.spin'
with ZipFile(p) as z:
 assert z.testzip() is None,'Corrupt deployment ZIP'
 names=z.namelist(); jars=[n for n in names if n.rsplit('/',1)[-1]==expected+'-'+version+'.jar'];assert len(jars)==1,('Expected bundle JAR missing',names)
 with ZipFile(io.BytesIO(z.read(jars[0]))) as j:
  mf=j.read('META-INF/MANIFEST.MF').decode().replace('\r\n ','').replace('\n ','')
  attrs=dict(line.split(': ',1) for line in mf.splitlines() if ': ' in line)
  assert attrs.get('Bundle-SymbolicName','').split(';')[0]==expected,attrs
  assert attrs.get('Bundle-Version')==version,attrs
  assert attrs.get('RxBundle-IsApplication','').lower()==str(kind=='app').lower(),attrs
  if kind=='library':
   # Runtime frontend must be present somewhere inside bundle or package, not just generated on disk.
   assets=[n for n in j.namelist()+names if n.endswith('.js')];assert assets,'No JavaScript in package or bundle'
   manifest='com-yrell-spin-lib.json'
   raw=[z.read(n) for n in names if Path(n).name==manifest]+[j.read(n) for n in j.namelist() if Path(n).name==manifest]
   assert raw,'SDK frontend manifest missing'
   def has(v):
    if isinstance(v,dict):return 'com-yrell-spin-wheel' in v or any(has(x) for x in v.values())
    if isinstance(v,list):return any(has(x) for x in v)
    return v=='com-yrell-spin-wheel'
   assert all(has(json.loads(r).get('viewComponents',[])) for r in raw),'Spin Wheel missing in SDK manifest; deployment blocked'
  else:
   assert 'com.yrell.spin.lib;'+version in attrs.get('RxBundle-Dependencies',''),attrs
 if kind=='app':
  root=Path(__file__).resolve().parents[1]/'app/definitions'
  upgrade=os.environ.get('YSP_UPGRADE','0')=='1'
  seed={str(f.relative_to(root)) for f in root.rglob('*') if f.is_file() and f.suffix in ('.data','.options')}
  if upgrade:
   assert not any(n.endswith(s) for n in names for s in seed), 'Upgrade archive contains demo seed files'
  missing=[str(f.relative_to(root)) for f in root.rglob('*') if f.is_file() and (not upgrade or str(f.relative_to(root)) not in seed) and not any(n.endswith(str(f.relative_to(root))) for n in names)]
  assert not missing,('App definitions missing from SDK package',missing)
  for f in root.rglob('*'):
   if not f.is_file() or (upgrade and str(f.relative_to(root)) in seed):continue
   rel=str(f.relative_to(root)); matches=[n for n in names if n==rel or n.endswith('/'+rel)]
   assert len(matches)==1,('Ambiguous definition path',rel)
   # SDK may serialize or reformat definitions; content integrity is checked on source and staging, not byte equality of native exports.
print('[YSP] Package identity and content PASS:',p)
