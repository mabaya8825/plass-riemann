"""Publish the verified Google Sheets snapshot without per-visitor API calls.
Usage: python sync_catalog.py exported_database.xlsx app/catalog.json
Requires openpyxl (used only to read the exported workbook).
"""
import json, pathlib, sys
from openpyxl import load_workbook

source, target=map(pathlib.Path,sys.argv[1:3])
w=load_workbook(source,read_only=True,data_only=True)
def rows(name):
    for row in list(w[name].values)[1:]:
        if row[0] is not None: yield row
data={
 'zeros':[{'id':int(i),'re':float(r),'t':str(t),'source':str(s)} for i,r,t,s,*_ in rows('Zeros')],
 'visuals':[{'section':s,'id':int(i),'title':t,'start':float(a),'end':float(b),'source':url} for s,i,t,a,b,url,*_ in rows('Visualizations')],
 'primes':[{'x':int(x),'pi':int(p),'estimate':float(e)} for x,p,e,*_ in rows('Prime Statistics')],
 'lessons':[{'title':t,'body':b} for i,t,b,*_ in rows('Lessons')],
 'sources':[{'title':t,'url':u} for t,u,*_ in rows('References')]
}
assert data['zeros'] and all(z['re']==0.5 and float(z['t'])>0 for z in data['zeros'])
assert len({z['id'] for z in data['zeros']})==len(data['zeros'])
assert all(0<=v['start']<v['end']<=100 for v in data['visuals'])
target.write_text(json.dumps(data,separators=(',',':'),ensure_ascii=False))
print('Exported catalog:',target)
