import urllib.request as u,urllib.parse as p,json
url="https://clinicaltrials.gov/api/v2/studies?"
params={"query.cond":"malaria","query.term":"AREA[StartDate]RANGE[2015-01-01, 2024-12-31]","fields":"NCTId,StudyType,StartDate,LocationCountry,Phase,LeadSponsorClass","pageSize":1000,"countTotal":"true"}
from pathlib import Path
import datetime
out=Path(__file__).resolve().parent
studies=[]
while True:
 with u.urlopen(url+p.urlencode(params),timeout=50) as r:
  page=json.load(r)
 studies.extend(page['studies'])
 if not page.get('nextPageToken'):break
 params['pageToken']=page['nextPageToken']
assert len(studies)==page['totalCount']
params.pop('pageToken',None)
snapshot={'retrieved_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source':url+p.urlencode(params),'total':len(studies),'studies':studies}
(out/'snapshot.json').write_text(json.dumps(snapshot,separators=(',',':')),encoding='utf8')
print(len(studies),snapshot['retrieved_utc'])
print(sorted(set(x.get('country','?') for z in studies for x in z['protocolSection'].get('contactsLocationsModule',{}).get('locations',[]))))
