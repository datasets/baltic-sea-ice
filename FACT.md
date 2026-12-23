# Fact sheet (excluded from DataHub sync)

Run `python3 scripts/facts.py` to print these again. Retrieved 23 December 2026.

```
Average, 1997-2026: 135900 km2, 32.4% of the sea | 1720-1899: 231028 km2, 55.0% of the sea | ratio 0.59
30-winter averages, lowest: [(135900, 2026), (138400, 2024), (138700, 2025)] highest: (267467, 1810)
Smallest winters: [(37000, 2020), (49000, 2008), (51000, 2015), (58000, 1930), (60000, 1989), (61000, 1939)] | 2020 share 8.8%
Whole sea frozen: 16 [1740, 1754, 1789, 1799, 1809, 1830, 1838, 1867, 1871, 1877, 1881, 1888, 1893, 1940, 1942, 1947]
Longest runs of winters under 200,000 km2: [(15, 2012, 2026), (10, 1930, 1939), (7, 1909, 1915), (6, 1997, 2002)]
Largest since 2012: (181000, 2026) | 2011: 309000
Severe since 1988: [2011] | 1930s average 116900 | 1990s 134600
Mild in the latest 30 with FMI's 115,000 limit: 13
1727–1756 217800 51.9% mild 9 average 10 severe 11 whole sea 2
1757–1786 251900 60.0% mild 6 average 9 severe 15 whole sea 0
1787–1816 257900 61.4% mild 4 average 11 severe 15 whole sea 3
1817–1846 233533 55.6% mild 10 average 8 severe 12 whole sea 2
1847–1876 229333 54.6% mild 9 average 8 severe 13 whole sea 2
1877–1906 205100 48.8% mild 10 average 11 severe 9 whole sea 4
1907–1936 185267 44.1% mild 10 average 14 severe 6 whole sea 0
1937–1966 200400 47.7% mild 10 average 12 severe 8 whole sea 3
1967–1996 194633 46.3% mild 9 average 16 severe 5 whole sea 0
1997–2026 135900 32.4% mild 16 average 13 severe 1 whole sea 0
```

"About a tenth of the sea" for 2020 is 8.8%. The class limits (mild under 130,000 square km, severe 270,000 or more), the method and the counts the build checks (7 mild and 6 severe winters in 1950-1979, 16 and 1 in 1996-2025) are in the text of https://www.eea.europa.eu/en/analysis/indicators/arctic-and-baltic-sea-ice. "1720 = 1719-20" is a column heading in the data package of the Agency's January 2025 chart. Sea area of 420,000 square km and the one-tenth rule: https://en.ilmatieteenlaitos.fi/icestatistics. Mild limit of 115,000: https://en.ilmatieteenlaitos.fi/sea-records. Ice service material from 1941: https://edmed.seadatanet.org/report/2049/.

SMHI against the Agency, winters 2018 to 2025: 175, 88, 37, 127, 93, 81, 135 and 85 thousand square km in both (`archive/smhi-winters.csv`). For 2015 they differ: SMHI's report gives 44,000 square km, the Agency 51,000. SMHI says it used a coarser grid before 2019 (https://www.smhi.se/klimat/klimatet-da-och-nu/klimatindikatorer/is-och-snotacke/havsis).

The Finnish Meteorological Institute lists the same 181,000 for 2025-26 (https://en.ilmatieteenlaitos.fi/ice-winter-2025-2026) and calls it average. Its website terms do not allow data to be copied from its pages into other online services, so no script reads them and the figure here is SMHI's.

Severe winters: 74 of 180 in 1720-1899, 21 of 97 in 1900-1996, 1 of 30 in 1997-2026; 1757-1816 is the highest 60 (30). Ten-winter averages: 1930-1939 116,900; 2017-2026 109,000; lowest 95,000 (2014-2023). Seinä and Palosuo 1993 (https://helda.helsinki.fi/handle/10138/157392) give the 420,000 area "to the line Grimstad-Skagen", are not certain of full cover in 1947, and give 1838 as 410,000.
