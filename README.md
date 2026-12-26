# Air Quality Analytics | Five Chinese Cities

How did PM2.5 vary across five cities in 2014–2015? This project explores **84,255 observed hourly readings** using a Jupyter notebook and an interactive Python desktop app.

![Monthly PM2.5 trends across the five cities](results/monthly_trends.png)

## Findings

Beijing recorded the highest mean at **90.27 µg/m³**, more than twice Guangzhou's **44.52 µg/m³**. Beijing and Chengdu shared a median of 63 despite different averages. The distribution view helps explore how high readings affect those means.

| City | Observed hours | Mean PM2.5 (µg/m³) | Median (µg/m³) |
|---|---:|---:|---:|
| Beijing | 17,292 | 90.27 | 63 |
| Chengdu | 17,124 | 77.11 | 63 |
| Guangzhou | 16,593 | 44.52 | 37 |
| Shanghai | 16,947 | 50.27 | 40 |
| Shenyang | 16,299 | 78.77 | 59 |

None of the five weekday–weekend comparisons reached significance at 0.05 after adjustment. This does not establish equal pollution levels. Missing hours, temporal dependence and station coverage limit interpretation.

[City summaries](results/city_summary.csv) · [Welch tests](results/tests.csv) · [Seasonal results](results/seasonal.csv)

## Explore the app

Use Python 3.10+ with Tkinter on a graphical desktop. From the repository root run

```bash
python -m pip install -r requirements.txt
python app.py
```

Select a city and switch between monthly trends, weather correlations, distributions, weekend comparisons and PCA. The app reads Cleaned_Data.csv and the saved results directly.

## Reproduce the analysis

Run `jupyter notebook Project.ipynb` and execute the cells in order from the repository root. This regenerates the cleaned table and results. Keep the raw/ and results/ folders in place.

The [notebook](Project.ipynb) checks missing readings, validates gap filling, engineers time and weather features, fits distributions and compares standardized city-month profiles with PCA and K-Means. The first two components capture **72.39%** of the variance.

![City-month profiles projected onto two principal components](results/pca.png)

## Data attribution

Chen, S. (2016). [PM2.5 Data of Five Chinese Cities](https://doi.org/10.24432/C52K58). UCI Machine Learning Repository. Data licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The five input files cover 2010–2015. The analysis selects comparable US Post measurements for 2014–2015, aligns city-hour records and adds derived features. PM_observed preserves the original readings for descriptive statistics.
