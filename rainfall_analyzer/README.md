# Lagos Rainfall Analyzer

#### Video Demo: https://youtu.be/0hxXhZWDBfE

#### Description:
A command-line tool that analyzes daily rainfall for any given city in Lagos State, all through 2025. It highlights reports totals, rainy days, the longest dry spell, and a chart illustrating monthly rainfall.

![Monthly rainfall chart](monthly_rainfall.png)

## Key Findings (2025, Ikeja)
- Total rainfall: 1352.4 mm
- Wettest month: June (282.0 mm), with a second peak in September (227.5 mm)
- Heaviest single day: 39.9 mm on 2025-09-16
- Rainy days (>= 1 mm): 249 days
- Longest dry spell: 16 days

## How to Run
pip install -r requirements.txt
python project.py "City name"
pytest test_project.py

## Project Files
- **project.py**: `main()` and the analysis functions: `calculate_total`,
  `calculate_average`, `get_monthly_rainfall`, `get_max_rainfall`,
  `count_rainy_days`,`plot_monthly_rainfall`, `longest_dry_spell`.
- **analyzer.py**: `load_data()` and `validate_data()`.
- **test_project.py**: pytest tests for every function in `project.py`.
- **fetch_data.py**: script that downloads the data of the city of analysis.
- **rainfall.csv**: the dataset (`date,rainfall_mm`).
- **requirements.txt**: imported libraries.

## Design Choices
-  All functions were designed such that they do not return strings, because another function might need their output values for further calculations.
- `validate_data` is set such that it raises `ValueError` with the row number so that in a case of missing or faulty data, the user can easily locate the source of the error.
- I designed the threshold for what counts as a rainy day to be 1.0 mm to adhere to standardized data libraries like World Meterological Organizastion (WMO).
- I intended to work strictly with weekly recordings to reduce data volume and by extension, room for error. but during the process, functions like `count_rainy_days` and `longest_dry_spell` required daily observations, so i switched.

## Data Source & Limitations
Open-Meteo Historical Weather API (ERA5 reanalysis)
These are modeled estimates, not rain-gauge readings, and because of this, the rainy-day count may be higher than what a single rain gauge would record. Also,a single point doesn't represent the whole region.
Open-Meteo's historical rainfall comes with a grid with cells about 10-25km wide, so nearby cities may fall into the same cell and thus, might produce nearly identical results. 