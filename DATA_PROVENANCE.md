# Dataset provenance

Dataset: UCI Bike Sharing Dataset, hourly file `hour.csv`. Original source: Fanaee-T, H. (2013), UCI Machine Learning Repository, DOI https://doi.org/10.24432/C5W894. The official UCI page describes the Capital Bikeshare hourly/daily data from 2011–2012, marks the associated task as regression, states that the dataset has no missing values, and specifies CC BY 4.0 (accessed 27 November 2026).

The bundled hourly CSV has 17,379 rows and 17 columns. The project is using `hour.csv` specifically, not the separate daily file. The local copy avoids runtime internet downloads and SSL issues. Its SHA-256 checksum is recorded in `reports/run_summary.json`.

`cnt` is the total hourly rental count. `casual` and `registered` add to `cnt` and are excluded from modelling to prevent target leakage. `instant` is a record identifier and is excluded. Weather measurements are normalised in the source dataset: temperature and feeling temperature are normalised from stated Celsius ranges; humidity and wind speed are scaled. Do not report them as raw physical units without reversing the source normalisation.

Season codes in the official dataset: 1 winter, 2 spring, 3 summer, 4 fall. Weekday code 0 is Sunday in this hourly file.

Attribution: Fanaee-T, H. (2013). *Bike Sharing* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5W894. Licence: Creative Commons Attribution 4.0 International (CC BY 4.0). Include attribution and verify citation requirements before submission.
