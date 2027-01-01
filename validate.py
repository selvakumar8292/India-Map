import json, math
from pathlib import Path
root=Path(__file__).resolve().parent
p=json.loads((root/'places.json').read_text()); ids=set(); names=set()
for x in p:
 assert x['id'] not in ids, 'duplicate ID';ids.add(x['id'])
 assert all(isinstance(x[k],str) and x[k].strip() for k in ['name','state','category','note'])
 assert math.isfinite(x['lat']) and -90<=x['lat']<=90 and math.isfinite(x['lon']) and -180<=x['lon']<=180
 key=(x['name'].casefold(),x['state']);assert key not in names,'duplicate name/state';names.add(key)
assert len(set(x['state'] for x in p))==36
assert json.loads((root/'api/v1/places.json').read_text())==p
assert len(json.loads((root/'api/v1/places.geojson').read_text())['features'])==len(p)
print(f'PASS: {len(p)} starter records, 36 state/UT labels, unique IDs and name/state pairs; valid coordinate ranges. No factual verification implied.')
