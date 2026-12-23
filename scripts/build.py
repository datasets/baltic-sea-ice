"""Build data/*.csv from archive/eea-baltic-ice.csv and archive/smhi-winters.csv.
    python3 scripts/build.py        (standard library only)

baltic-sea-ice.csv: one row per winter. by-period.csv: ten 30-winter periods, counted back from the latest winter.
The EEA file gives every winter it has. A winter it lacks comes from SMHI's yearly ice report, and only while
SMHI and the EEA agree on every winter they share.
Classes use the EEA's limits: mild under 130,000 square km, severe 270,000 or more.
Stops if a column changes, a winter is missing or repeated, a value is out of range, the sources disagree, the
moving average the EEA prints can't be reproduced, or the EEA's own counts of mild and severe winters don't match.
"""
import csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SEA, MILD, SEVERE, SPAN, PERIODS = 420_000, 130_000, 270_000, 30, 10


def stop(msg):
    raise SystemExit(f"build: {msg}")


def read(name):
    with open(ROOT / "archive" / name, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write(name, header, rows):
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def winter(y):
    return f"{y - 1}-{y}" if y % 100 == 0 else f"{y - 1}-{y % 100:02d}"


def kind(km2):
    return "mild" if km2 < MILD else "severe" if km2 >= SEVERE else "average"


def mean(a, b):
    return sum(ice[y] for y in range(a, b + 1)) / (b - a + 1)


raw = read("eea-baltic-ice.csv")
MOVING = "15-year moving average (centred)"
if set(raw[0]) != {MOVING, "Annual extent", "Years"}:
    stop(f"EEA columns changed: {list(raw[0])}")
raw = [r for r in raw if any(r.values())]
ice = {int(r["Years"]): int(float(r["Annual extent"])) for r in raw}
if len(ice) != len(raw) or sorted(ice) != list(range(1720, max(ice) + 1)) or max(ice) < 2025:
    stop("EEA winters are missing or repeated")
for r in raw:
    y = int(r["Years"])
    if r[MOVING] and abs(float(r[MOVING]) - mean(y - 7, y + 7)) > 1:
        stop(f"{y}: the EEA's moving average is {r[MOVING]}, ours {mean(y - 7, y + 7):.0f}")
for a, b, mild, severe in ((1950, 1979, 7, 6), (1996, 2025, 16, 1)):  # counts in the EEA's text
    got = [kind(ice[y]) for y in range(a, b + 1)]
    if (got.count("mild"), got.count("severe")) != (mild, severe):
        stop(f"{a}-{b}: {got.count('mild')} mild and {got.count('severe')} severe winters, the EEA says {mild} and {severe}")

source = {y: "EEA/FMI" for y in ice}
last_eea = max(ice)
for r in read("smhi-winters.csv"):
    y, v = int(r["year"]), int(r["max_ice_km2"])
    if y <= last_eea:
        if ice[y] != v:
            stop(f"{y}: the EEA says {ice[y]}, SMHI {v}")
    else:
        ice[y], source[y] = v, "SMHI"
last = max(ice)
if sorted(ice) != list(range(1720, last + 1)):
    stop("a winter is missing after the EEA series ends")
if not all(30_000 <= v <= SEA for v in ice.values()):
    stop("a value is out of range")

rows = []
for y in sorted(ice):
    avg = mean(y - SPAN + 1, y) if y - SPAN + 1 >= 1720 else None
    rows.append([y, winter(y), ice[y], round(100 * ice[y] / SEA, 1), kind(ice[y]), "" if avg is None else round(avg),
                 "reconstruction" if y <= 1940 else "ice service", source[y]])
write("baltic-sea-ice.csv", ["year", "winter", "max_ice_km2", "share_of_sea_percent", "winter_class",
                             "average_30_winters_km2", "method", "source"], rows)

rows = []
for i in range(PERIODS):
    b = last - SPAN * (PERIODS - 1 - i)
    a = b - SPAN + 1
    kinds = [kind(ice[y]) for y in range(a, b + 1)]
    rows.append([i + 1, f"{a}–{b}", a, b, round(mean(a, b)), round(100 * mean(a, b) / SEA, 1), kinds.count("mild"),
                 kinds.count("average"), kinds.count("severe"), sum(ice[y] == SEA for y in range(a, b + 1))])
write("by-period.csv", ["period_number", "period", "first_year", "last_year", "average_max_ice_km2", "average_share_of_sea_percent",
                        "mild_winters", "average_winters", "severe_winters", "winters_whole_sea_frozen"], rows)
print(f"{len(ice)} winters, 1720 to {last}; EEA series to {last_eea}, then SMHI")
