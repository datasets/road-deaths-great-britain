"""Download DfT table RAS0101 (reported road collisions, casualties and vehicles, Great Britain, from 1926) into
archive/ras0101.ods. The file's URL changes with each release, so it is found on the GOV.UK page
"Road safety statistics: data tables" through the GOV.UK Content API.
    python3 scripts/fetch.py        (standard library only)
"""
import json, pathlib, re, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
PAGE = "https://www.gov.uk/api/content/government/statistical-data-sets/road-safety-statistics-data-tables"


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60) as r:
        return r.read()


urls = sorted(set(re.findall(r"https://assets\.publishing\.service\.gov\.uk/[^\"\\ ]*/ras0101\.ods", get(PAGE).decode())))
if len(urls) != 1:
    raise SystemExit(f"fetch: expected one ras0101.ods link, found {urls}")
(ROOT / "archive").mkdir(exist_ok=True)
(ROOT / "archive" / "ras0101.ods").write_bytes(get(urls[0]))
(ROOT / "archive" / "source.json").write_text(json.dumps({"url": urls[0]}, indent=2) + "\n")
print("archive/ras0101.ods from", urls[0])
