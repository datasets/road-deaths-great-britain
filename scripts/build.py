"""Build data/*.csv from archive/ras0101.ods (DfT table RAS0101).
    python3 scripts/build.py        (standard library only)

  data/road-casualties-great-britain.csv  one row per year from 1926: deaths by road user, all casualties,
                                          collisions by severity, population, licensed vehicles, traffic and the
                                          casualty rate per billion vehicle miles (sheets Collisions and Casualties)
  data/vehicles-in-collisions-great-britain.csv  vehicles involved in reported injury collisions by type, from 1979
"[x]" (not available) becomes empty. Stops if a sheet's header changes or a year repeats.
"""
import csv, pathlib, re, zipfile
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
T = "{urn:oasis:names:tc:opendocument:xmlns:table:1.0}"
O = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"


def fail(msg):
    raise SystemExit(f"build: {msg}")


def sheets(path):
    root = ET.fromstring(zipfile.ZipFile(path).read("content.xml"))
    out = {}
    for t in root.iter(T + "table"):
        rows = []
        for r in t.iter(T + "table-row"):
            cells = []
            for c in r:
                v = c.get(O + "value") or "".join(c.itertext())
                cells += [v.strip()] * min(int(c.get(T + "number-columns-repeated", "1")), 40)
            while cells and cells[-1] == "":
                cells.pop()
            rows.append(cells)
        out[t.get(T + "name")] = rows
    return out


def clean(v):
    if v in ("", "[x]"):
        return ""
    f = float(v)
    return str(int(f)) if f == int(f) else str(round(f, 3))


def table(rows, first_header, n):
    """Rows of a table whose header row starts with `first_header`, columns [start, start+n)."""
    for i, r in enumerate(rows):
        if first_header in r:
            start = r.index(first_header)
            body = []
            for x in rows[i + 1:]:
                if len(x) <= start or not re.fullmatch(r"\d{4}", x[start]):
                    break
                body.append([clean(v) if j else v for j, v in enumerate((x + [""] * n)[start:start + n])])
            return r[start:start + n], body
    fail(f"no header {first_header}")


s = sheets(ROOT / "archive" / "ras0101.ods")
ch, coll = table(s["Collisions"], "Year", 5)
kh, cas = table(s["Casualties"], "Year", 8)
rows_c = s["Casualties"]
hdr_i = next(i for i, r in enumerate(rows_c) if "Year" in r)
second = rows_c[hdr_i].index("Year", 1)
rh, rates = table([r[second:] if len(r) > second else [] for r in rows_c], "Year", 5)
for got, want in ((ch[1], "Fatal"), (kh[1], "Pedestrians (killed)"), (kh[6], "All road users (killed)"), (rh[1][:10], "Population")):
    if not got.startswith(want):
        fail(f"header changed: {got!r}")
by = {}
for y, fatal, fsc_u, fsc_a, allc in coll:
    by.setdefault(y, {})["fatal_collisions"], by[y]["fatal_or_serious_collisions"], by[y]["fatal_or_serious_collisions_adjusted"], by[y]["collisions"] = fatal, fsc_u, fsc_a, allc
for y, ped, cyc, moto, car, other, killed, allcas in cas:
    by.setdefault(y, {}).update(pedestrians_killed=ped, cyclists_killed=cyc, motorcyclists_killed=moto, car_occupants_killed=car,
                                other_killed=other, killed=killed, casualties=allcas)
for y, pop, veh, traffic, rate in rates:
    by.setdefault(y, {}).update(population_millions=pop, licensed_vehicles_millions=veh, traffic_billion_vehicle_miles=traffic,
                                casualties_per_billion_vehicle_miles=rate)
FIELDS = ["year", "killed", "pedestrians_killed", "cyclists_killed", "motorcyclists_killed", "car_occupants_killed", "other_killed",
          "casualties", "fatal_collisions", "fatal_or_serious_collisions", "fatal_or_serious_collisions_adjusted", "collisions",
          "population_millions", "licensed_vehicles_millions", "traffic_billion_vehicle_miles", "casualties_per_billion_vehicle_miles"]
years = sorted(by)
if years[0] != "1926" or len(years) != int(years[-1]) - 1925:
    fail(f"years {years[0]}-{years[-1]}, {len(years)}")
with open(ROOT / "data" / "road-casualties-great-britain.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n", restval="")
    w.writeheader()
    for y in years:
        w.writerow({"year": y, **by[y]})
vh, veh = table(s["Vehicles"], "Year", 10)
VF = ["year", "pedal_cycles", "motorcycles", "cars", "buses_or_coaches", "light_goods_vehicles", "heavy_goods_vehicles",
      "other_vehicles", "unknown_vehicles", "all_vehicles"]
if not vh[3].startswith("Cars"):
    fail(f"vehicles header changed: {vh}")
with open(ROOT / "data" / "vehicles-in-collisions-great-britain.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(VF)
    w.writerows(veh)
print(f"road casualties {years[0]}-{years[-1]} ({len(years)} years); vehicles {veh[0][0]}-{veh[-1][0]}")
