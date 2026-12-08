from pathlib import Path
import json,xml.etree.ElementTree as ET,re
root=Path(__file__).resolve().parents[2]; seed=json.loads((root/'shared/demo-data.json').read_text()); seen=set()
def read(p):return json.loads('\n'.join(l.split(' : ',1)[1] for l in p.read_text().splitlines() if l.startswith('   definition')))
for sdk in ('26.2.01','26.3.01'):
 db=root/sdk/'app/definitions/db'; ids=set(); views={}; total=0
 for n,rows in seed.items():
  d=read(db/'record'/f'{n}.def'); assert d['name']=='com.yrell.spin:'+n; assert {x['id'] for x in d['fieldDefinitions']} >= {1,379,*range(536870913,536870920)};p=db/'record'/f'{n}.data';s=p.read_text(); xml=''.join(l.split(' : ',1)[1] for l in s.splitlines() if l.startswith('   data '));records=ET.fromstring(xml);assert len(records)==len(rows); total+=len(records)
  for item,row in zip(records,rows):
   assert item.findtext('f379__ID')==row['recordId']; assert row['recordId'] not in ids;ids.add(row['recordId']); assert item.findtext('f536870_13_Selection_ID')==row['id'];assert item.findtext('f536870_14_Label')==row['label'];assert item.findtext('f536870_18_Weight')==str(row['weight']);assert item.findtext('f536870_19_Enabled')==row['enabled']
  assert (db/'record'/f'{n}.options').exists()
  mapping=''.join(l.split(' : ',1)[1] for l in s.splitlines() if l.startswith('   data-mapping')).replace('\x01','\n');ET.fromstring(mapping)
 for p in (db/'view').glob('Spin Demo*.def'):
  d=read(p);views[d['guid']]=d;v=d['componentDefinitions'][0]['componentDefinitions'][0];assert v['type']=='com-yrell-spin-wheel'; prop=v['propertiesByName'];assert prop['sourceRecord']=='' or prop['sourceRecord'].split(':')[1] in seed
  if prop['selectionMode']=='preselected': assert prop['preselectedRecordId'] in ids
 assert len(views)==8
 shell=read(db/'view/BMC Modern Shell.def');menu=shell['componentDefinitions'][0]['componentDefinitions']; assert {x['propertiesByName']['viewDefinitionName'] for x in menu}==set(views)
 c=(db/'container/com.yrell.spin.def').read_text(); assert int(re.search(r'num-references : (\d+)',c)[1])==c.count('reference {');
 for length,name in re.findall(r'4\\(\d+)\\(com\.yrell\.spin:[^\\]+)\\',c):assert int(length)==len(name),(length,name)
 assert total==172
 print(f'PASS {sdk}: {total} seed rows, 4 record definitions, 8 scenarios, native shell and references')
