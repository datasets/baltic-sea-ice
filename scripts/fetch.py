"""Download the Baltic Sea ice series that the European Environment Agency publishes for the Finnish Meteorological Institute.
    python3 scripts/fetch.py        (standard library only)

Writes archive/eea-baltic-ice.csv as downloaded and archive/sources.json (URL, bytes, sha256, date).
archive/smhi-winters.csv is copied by hand from SMHI's yearly ice reports; this script leaves it alone.
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://www.eea.europa.eu/en/analysis/indicators/arctic-and-baltic-sea-ice/maximum-extent-of-ice/@@download/file"

for attempt in range(1, 6):
    try:
        with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=90) as r:
            body = r.read()
        text = body.decode("utf-8-sig")
        break
    except Exception as e:  # noqa: BLE001 - retry network errors and cut-off replies, then fail loudly
        if attempt == 5:
            raise SystemExit(f"fetch: {URL}: {e}")
        time.sleep(10 * attempt)
if "Annual extent" not in text.splitlines()[0] or len(text.splitlines()) < 300:
    raise SystemExit(f"fetch: not the file expected; it starts {text[:120]!r}")
ARCHIVE.mkdir(exist_ok=True)
(ARCHIVE / "eea-baltic-ice.csv").write_bytes(body)
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA,
        "files": [{"name": "eea-baltic-ice.csv", "url": URL, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()}]}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
print(f"{len(text.splitlines())} lines, {len(body)} bytes")
