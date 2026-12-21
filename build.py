"""Rebuild with Python 3.10+ using the included registry snapshot."""
from pathlib import Path
import csv,json,re,sqlite3
d=Path(__file__).resolve().parent
data=json.loads((d/'snapshot.json').read_text(encoding='utf8'))
db=sqlite3.connect(':memory:')
db.execute('PRAGMA foreign_keys=ON')
db.executescript((d/'analysis.sql').read_text())
regions={
'Africa':'Algeria|Angola|Benin|Botswana|Burkina Faso|Burundi|Cabo Verde|Cameroon|Central African Republic|Chad|Comoros|Democratic Republic of the Congo|Republic of the Congo|Côte d’Ivoire|Djibouti|Egypt|Equatorial Guinea|Eritrea|Eswatini|Ethiopia|Gabon|The Gambia|Ghana|Guinea|Guinea-Bissau|Kenya|Lesotho|Liberia|Libya|Madagascar|Malawi|Mali|Mauritania|Mauritius|Morocco|Mozambique|Namibia|Niger|Nigeria|Rwanda|São Tomé and Príncipe|Senegal|Seychelles|Sierra Leone|Somalia|South Africa|South Sudan|Sudan|Tanzania|Togo|Tunisia|Uganda|Zambia|Zimbabwe',
'Asia':'Afghanistan|Bangladesh|Burma|Cambodia|China|India|Indonesia|Laos|Malaysia|Nepal|Pakistan|Thailand|Vietnam',
'Americas':'Brazil|Canada|Colombia|French Guiana|Peru|Suriname|United States',
'Europe':'Belgium|France|Germany|Italy|Netherlands|Sweden|Switzerland|United Kingdom',
'Oceania':'Australia|New Caledonia|Papua New Guinea'}
mapping={c:r for r,names in regions.items() for c in names.split('|')}
rows=[]
for item in data['studies']:
 p=item['protocolSection']
 n=p['identificationModule']['nctId']
 y=int(p['statusModule']['startDateStruct']['date'][:4])
 m=p['designModule']
 kind=m['studyType']
 phase=' + '.join(m.get('phases',[])) or 'Unreported'
 sponsor=p['sponsorCollaboratorsModule']['leadSponsor']['class']
 assert re.fullmatch(r'NCT[0-9]{8}',n) and 2015<=y<=2024
 assert kind in ('INTERVENTIONAL','OBSERVATIONAL')
 db.execute('INSERT INTO studies VALUES(?,?,?,?,?)',(n,y,kind,phase,sponsor))
 places=[x['country'] for x in p.get('contactsLocationsModule',{}).get('locations',[]) if x.get('country')]
 for c in places:db.execute('INSERT INTO locations VALUES(?,?,?)',(n,c,mapping[c]))
 rows.append([n,y,kind.title(),sorted(set(places)),phase,sponsor])
rows.sort()
assert len(rows)==data['total']
def export(name):
 cur=db.execute('SELECT * FROM '+name)
 with (d/(name+'.csv')).open('w',newline='',encoding='utf8') as f:
  w=csv.writer(f);w.writerow([x[0] for x in cur.description]);w.writerows(cur)
for table in ['studies','study_country','country_counts','region_counts','annual','summary']:export(table)
a=[set(r[3]) & set(regions['Africa'].split('|')) for r in rows]
check=(len(rows),sum(not r[3] for r in rows),sum(bool(x) for x in a),sum(map(len,a)),sum(len(x)>1 for x in a),sum(max(len(x)-1,0) for x in a),sum(bool(x) and len(r[3])>len(x) for r,x in zip(rows,a)))
assert db.execute('SELECT * FROM summary').fetchone()==check
assert sum(x[1] for x in db.execute('SELECT * FROM country_counts'))==check[3]
assert check[2]+check[5]==check[3]
print('Global, unknown, Africa, pairs, multi, extra, cross-region',check)
for q in ['SELECT * FROM country_counts LIMIT 8','SELECT * FROM region_counts','SELECT * FROM annual','SELECT kind,count(*) FROM footprint WHERE africa_n>0 GROUP BY kind','SELECT nct,africa_n FROM footprint ORDER BY africa_n DESC LIMIT 2','SELECT count(*) FROM study_country','SELECT count(*) FROM country_counts']:
 print(db.execute(q).fetchall())
if (d/'template.html').exists():
 text=(d/'template.html').read_text(encoding='utf8')
 payload=json.dumps([rows,mapping,data['retrieved_utc']]).replace('<',r'\u003c')
 (d/'index.html').write_text(text.replace('/*SNAPSHOT*/',payload),encoding='utf8')

