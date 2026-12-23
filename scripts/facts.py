"""Print the exact values behind the README, charts and promotion claims.    python3 scripts/facts.py"""
import csv, pathlib
D = pathlib.Path(__file__).resolve().parent.parent / "data"
load = lambda n: list(csv.DictReader(open(D / n, encoding="utf-8")))
w = {int(r["year"]): r for r in load("baltic-sea-ice.csv")}
ice = {y: int(r["max_ice_km2"]) for y, r in w.items()}
last, SEA = max(ice), 420000
mean = lambda a, b: sum(ice[y] for y in range(a, b + 1)) / (b - a + 1)
show = lambda a, b: f"{a}-{b}: {mean(a, b):.0f} km2, {100 * mean(a, b) / SEA:.1f}% of the sea"
print("Average,", show(last - 29, last), "|", show(1720, 1899), "| ratio", round(mean(last - 29, last) / mean(1720, 1899), 2))
r30 = sorted((int(r["average_30_winters_km2"]), y) for y, r in w.items() if r["average_30_winters_km2"])
print("30-winter averages, lowest:", r30[:3], "highest:", r30[-1])
print("Smallest winters:", sorted((v, y) for y, v in ice.items())[:6], f"| 2020 share {100 * ice[2020] / SEA:.1f}%")
full = [y for y in ice if ice[y] == SEA]
print("Whole sea frozen:", len(full), full)


def runs(test):
    out, start = [], None
    for y in range(1720, last + 2):
        if y <= last and test(ice[y]):
            start = start or y
        elif start:
            out.append((y - start, start, y - 1))
            start = None
    return sorted(out, reverse=True)


print("Longest runs of winters under 200,000 km2:", runs(lambda v: v < 200000)[:4])
print("Largest since 2012:", max((v, y) for y, v in ice.items() if y >= 2012), "| 2011:", ice[2011])
print("Severe since 1988:", [y for y in ice if y >= 1988 and ice[y] >= 270000], "| 1930s average", round(mean(1930, 1939)), "| 1990s", round(mean(1990, 1999)))
print("Mild in the latest 30 with FMI's 115,000 limit:", sum(ice[y] < 115000 for y in range(last - 29, last + 1)))
for r in load("by-period.csv"):
    print(r["period"], r["average_max_ice_km2"], r["average_share_of_sea_percent"] + "%", "mild", r["mild_winters"], "average", r["average_winters"],
          "severe", r["severe_winters"], "whole sea", r["winters_whole_sea_frozen"])
