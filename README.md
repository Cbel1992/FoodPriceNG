# FoodPrice NG Dashboard Starter

## Files

- `app.py`: Streamlit dashboard source code
- `requirements.txt`: Python packages required
- Put `FoodPrice_NG_Synthetic_Demo_Data_2007_2026.xlsx` in this same folder.

## Run locally

1. Install Python 3.10 or newer.
2. Open a terminal/Command Prompt in this folder.
3. Create a virtual environment (recommended):
   - Windows: `py -m venv .venv` then `.venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
4. Install packages: `pip install -r requirements.txt`
5. Start dashboard: `streamlit run app.py`
6. Your browser should open the local dashboard, usually at `http://localhost:8501`.

Alternatively, upload the Excel workbook using the dashboard's sidebar file uploader.

## Dashboard features

- Date, state, market and commodity filters
- Latest-month summary metrics
- Commodity price trends
- State comparison
- Coefficient-of-variation volatility ranking
- Nigeria market overview using approximate state-centre markers
- Shopping-cost calculator using each commodity's reference unit
- Explicit synthetic-data warning

## Important data note

All records in the provided workbook are synthetic. They are not World Bank data or verified market prices. Keep the simulation warning visible until you replace the data with verified observations.

## Suggested next improvements

- Add an accurate Nigeria state-boundary GeoJSON map.
- Connect an approved data ingestion pipeline and database.
- Add unit-normalized prices before comparing commodities with different pack sizes.
- Add model evaluation and uncertainty intervals before publishing forecasts.
