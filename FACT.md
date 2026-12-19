# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
r={x['year']: x for x in csv.DictReader(open('data/road-casualties-great-britain.csv'))}
for y in ('1941','1966','2020','2025'): print(y, r[y]['killed'], r[y]['pedestrians_killed'], r[y]['traffic_billion_vehicle_miles'])
print(max((int(x['killed']), y) for y, x in r.items()), max((int(x['killed']), y) for y, x in r.items() if y > '1945'), min((int(x['killed']), y) for y, x in r.items()))
print(sorted(int(x['killed']) for y, x in r.items() if y >= '2012')[::13], len(r))
PY
```

Expected: 1941 9,169 (record; DfT note says 9,196); 1966 7,985 (post-war peak), 3,153 pedestrians, 111 bn vehicle miles; 2020 1,460 (lowest); 2025 1,538, 364 pedestrians, 346 bn vehicle miles. Deaths per bn miles 71.9 -> 4.44 (16x). 2012-2025 range 1,460-1,793. 100 years.
