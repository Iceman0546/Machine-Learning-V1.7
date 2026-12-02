# Data provenance and licence

**Dataset:** Bike Sharing (hourly, (that's why called hour.csv))  
**Original source:** UCI Machine Learning Repository, dataset 275  
**Citation:** Fanaee-T, H. (2013). *Bike Sharing* [Dataset]. UCI Machine Learning Repository. DOI: https://doi.org/10.24432/C5W894  
**Licence listed by UCI:** Creative Commons Attribution 4.0 International (CC BY 4.0). Licence terms: https://creativecommons.org/licenses/by/4.0/  
**Landing page:** https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset

The original data records hourly and daily rental-bike counts for Capital Bikeshare in Washington, DC, during 2011–2012, with weather and calendar fields. This notebook uses the hourly file.

The target `cnt` is the sum of `casual` and `registered`; those columns are excluded as target leakage. The identifier `instant` is excluded. The data are ordered by date and hour, with the last 20% held out as a chronological test set. Normalised weather values are retained in the source scale.

A mirror is used only as a download fallback if the official archive is unavailable. The source citation and licence refer to the original UCI dataset; verify the downloaded file matches the hourly UCI file before analysis.
