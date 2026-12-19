1,538 people died on Britain's roads in 2025, a fifth of the post-war peak of 7,985 in 1966, though traffic has tripled since. People killed and injured on Britain's roads every year since 1926, by road user, with collisions, traffic and population. From the Department for Transport, updated each year.

## What stands out

- **Far safer roads.** 7,985 people were killed in 1966 and 1,538 in 2025, while traffic grew from 111 billion to 346 billion vehicle miles. Per mile driven, deaths fell about sixteenfold.
- **Pedestrians gained most.** 3,153 pedestrians were killed in 1966 and 364 in 2025.
- **The worst years were in the war.** 9,169 people died in 1941, when blackout rules left roads unlit. The lowest total was 1,460 in 2020, during the pandemic lockdowns; apart from 2020, deaths have stayed between about 1,500 and 1,800 a year since 2012.

## Data

### data/road-casualties-great-britain.csv

One row per year from 1926: people killed (total and by road user: pedestrians, pedal cyclists, motorcyclists, car occupants, others), casualties of all severities, collisions (fatal, fatal or serious, all), population, licensed vehicles, traffic and casualties per billion vehicle miles.

### data/vehicles-in-collisions-great-britain.csv

Vehicles involved in reported injury collisions each year from 1979, by type.

## Caveats

- **Great Britain, not the UK.** Northern Ireland is not included.
- **Reported to police.** Figures are collisions reported to the police (STATS19); many non-fatal injuries go unreported. Deaths are counted if they occur within 30 days.
- **Serious injuries changed in 2016.** Police forces moved to injury-based severity reporting; use the adjusted fatal-or-serious column to compare across 2016.
- **Breaks.** Car occupants are counted separately only from 1979; traffic estimates change method in 1993. Population and licensed vehicles for 2025 repeat the 2024 figures in DfT's table.
- **Gaps.** Casualties are not available for 1939-41, collisions for 1939-43 and licensed vehicles for 1977; collision counts by severity start in 1979 and traffic in 1950.
- DfT's notes give the 1941 total as 9,196; its table gives 9,169, used here.

## Source and licence

Source: Department for Transport, table RAS0101, "Reported road collisions, casualties and vehicles involved, Great Britain, from 1926" (final results 2025, published 30 July 2026), from https://www.gov.uk/government/statistical-data-sets/road-safety-statistics-data-tables, downloaded 19 December 2026. `archive/` holds the file.

Licence: Open Government Licence v3.0. Contains public sector information from the Department for Transport.

## Upkeep

Updated annually: a GitHub Actions workflow (`.github/workflows/update.yml`) checks each month for a new RAS0101 (DfT publishes final figures each July), rebuilds the CSVs and commits them after the data gate passes.
