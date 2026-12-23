At the coldest point of an average winter, ice now covers about a third of the Baltic Sea. In the 1700s and 1800s it covered more than half. This dataset gives the largest area of ice each winter from 1719–20 to 2025–26: 307 winters without a gap.

Updated annually, once the European Environment Agency adds a winter (see Upkeep).

## What stands out

- **The past 30 winters had the least ice on record.** Their peaks averaged about 136,000 square km, the lowest for any 30 winters in a row since 1720. The highest 30-winter average, almost twice as much, ended in 1810.
- **Severe winters have nearly gone.** Only one of the past 30, 2010–11, was severe by the Environment Agency's measure. From 1720 to 1899 about four in ten were, and in the harshest stretch, 1757 to 1816, half.
- **The three smallest peaks have all come since 2008.** The record is the winter of 2019–20, when ice never covered more than 37,000 square km, about a tenth of the sea.
- **The whole sea used to freeze now and then.** The figures show it in 16 winters, the first in 1740 and the last in 1947. A [1993 Finnish study](https://helda.helsinki.fi/handle/10138/157392) isn't certain about 1947; the last winter it is sure of is 1942.
- **The latest winter was an ordinary one, and still the iciest since 2011.** Ice reached 181,000 square km in February 2026. That makes 15 winters in a row below 200,000, the longest such run in the record.
- **Mild spells are not new, but the latest is the mildest.** The 1930s averaged about 117,000 square km, less than the 1990s, 2000s or 2010s. The ten winters to 2026 averaged 109,000, and the ten to 2023 just 95,000, the lowest on record.

## Data

### data/baltic-sea-ice.csv

One row per winter: the largest area of ice in square km, its share of the sea, whether the winter was mild, average or severe, the average of the past 30 winters, how the figure was made and who published it. `year` is the year the winter ended, so 1720 means the winter of 1719–20.

### data/by-period.csv

Ten periods of 30 winters, counted back from the latest: average ice area, and how many winters were mild, average or severe.

## Caveats

- **Figures up to 1940 are estimates.** The Environment Agency says they were built from sources such as lighthouse observations, old newspapers, records of travel on ice, scientific articles, and air temperatures in Stockholm and Helsinki. The earliest are the roughest. From 1941 they come from the Finnish ice service, with satellites in recent decades; sources differ on when the change came, between 1941 and 1952.
- **It is one day per winter.** The figure is the peak, usually in February or March. It doesn't say how long the ice lasted or how thick it was.
- **Thin cover counts.** In the Finnish charts, water counts as ice-covered when at least a tenth of it is ice.
- **"Mild" depends on where you draw the line.** The Environment Agency puts it at 130,000 square km, which makes 16 of the past 30 winters mild. The Finnish Meteorological Institute [uses 115,000](https://en.ilmatieteenlaitos.fi/sea-records), which makes it 13.
- **Shares use 420,000 square km for the whole sea.** That includes the Kattegat, between Denmark and Sweden, and part of the Skagerrak beyond it.

## Source and licence

Winters to 2024–25: Finnish Meteorological Institute (Jouni Vainio, updating Seinä and Palosuo 1996 and Seinä et al. 2001), [published by the European Environment Agency](https://www.eea.europa.eu/en/analysis/indicators/arctic-and-baltic-sea-ice/maximum-extent-of-ice) and retrieved on 23 December 2026. The Agency describes the method on its [indicator page](https://www.eea.europa.eu/en/analysis/indicators/arctic-and-baltic-sea-ice).

Winter 2025–26: Källa: SMHI, the Swedish weather service, ["Havsis vintern 2025-2026"](https://www.smhi.se/klimat/klimatet-da-och-nu/arets-vatten/vattenaret/2026-09-23-havsis-vintern-2025-2026), 23 September 2026. SMHI's yearly reports give the same figure as the Environment Agency for each of the eight winters before it. They differ for 2015: 44,000 square km against the Agency's 51,000.

Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The Environment Agency [says](https://www.eea.europa.eu/en/legal-notice) that "Unless otherwise indicated", its "materials are published under the CC-BY license". The same page says this doesn't cover content from others, and this series comes from the Finnish Meteorological Institute; the Agency's page gives no separate terms for it. Credit the Agency and the Finnish Meteorological Institute. SMHI [allows](https://www.smhi.se/om-smhi/om-webbplatsen/upphovsratt-pa-smhis-webbplats) facts from its articles to be repeated if it is named as the source. The shares, averages and classes are DataHub's calculations.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/baltic-sea-ice/blob/main/.github/workflows/update.yml) downloads the Environment Agency's file on the 20th of January, March and November. When it includes a new winter, that figure replaces SMHI's. The build stops if a winter is missing, the two sources disagree, or our averages and counts of mild and severe winters stop matching the Agency's own. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
