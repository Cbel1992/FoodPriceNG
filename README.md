FoodPrice NG

Nigerian Food Price Intelligence Platform

«IMPORTANT DATA NOTICE: The current version of FoodPrice NG uses synthetic (dummy) demonstration data. The prices are not actual Nigerian market prices, verified historical observations or official World Bank figures. All charts, calculations and findings generated from this dataset are for demonstration and software-testing purposes only.»

---

1. Project Overview

FoodPrice NG is a proposed Nigerian Food Price Intelligence Platform designed to help individuals, businesses and other stakeholders understand how food prices vary across commodities, markets, states and time.

Food prices can differ from one market to another and change over time. These differences make it difficult for households, retailers, restaurants, distributors and bulk buyers to compare prices and plan purchases confidently.

FoodPrice NG aims to address this challenge by collecting, organising, analysing and visualising food-price information through an accessible, interactive platform.

The project combines data analytics, data visualisation and software development to transform structured food-price records into useful information that can support better-informed purchasing and business decisions.

The initial prototype uses an Excel dataset, Python-based data analysis and an interactive Streamlit dashboard.

Project status

The current version is a prototype developed with synthetic demonstration data. It demonstrates the proposed data workflow, analytical methods and dashboard functionality. It is not yet a live food-price monitoring service.

---

2. The Problem

Food prices in Nigeria are not necessarily the same across all locations. The price of a commodity may differ between states, between markets within the same state, and across different periods.

However, consumers and businesses may not have an accessible way to:

- Compare the prices of the same commodity across different markets.
- Monitor how food prices change over time.
- Identify commodities experiencing greater price variation.
- Estimate the cost of a planned basket of food items.
- Use historical price information to support purchasing and stock-planning decisions.

Food-price information may also be distributed across different sources, published in different formats, recorded using different measurement units or updated at different intervals.

Without a consistent process for collecting, validating and analysing this information, comparing prices and identifying useful patterns becomes difficult.

Problem statement

There is a need for an accessible, data-driven platform that organises food-price information across Nigerian markets and presents meaningful comparisons, trends and analytical insights to support better-informed food purchasing and business planning.

---

3. Why the Problem Matters

Food is an essential household expense and a major operating cost for many businesses.

Limited access to comparable price information can make it difficult for:

- Households to plan food budgets.
- Retailers to compare sourcing locations.
- Restaurants and caterers to estimate ingredient costs.
- Distributors to review market-level price differences.
- Researchers and analysts to study food-price patterns.

A platform that organises food-price information into a consistent structure can make it easier for users to explore and interpret available data.

It is important to note that price differences alone do not explain why prices change. Factors such as transportation costs, weather conditions, seasonality, exchange rates, insecurity, supply conditions and government policies require additional datasets before their influence can be analysed.

---

4. The Proposed Solution

FoodPrice NG will provide a central platform for exploring food-price information by commodity, location and date.

The proposed solution focuses on five core capabilities:

1. Price tracking: Organise monthly price records by commodity, market, state, unit and date.
2. Price comparison: Compare the same commodity across selected states and markets.
3. Trend analysis: Visualise how food prices change over time.
4. Volatility analysis: Identify commodities with greater variation in their recorded prices.
5. Shopping-cost calculator: Estimate the cost of selected quantities using available price records.

Additional features, such as price alerts, downloadable reports and forecasting, may be introduced in later development stages.

Value proposition

FoodPrice NG aims to make food-price information easier to understand and use by converting structured price records into accessible comparisons, trends and planning tools.

---

5. Project Aim and Objectives

Main aim

To develop a data-driven platform that analyses food-price variation across Nigerian commodities, markets, states and time.

Specific objectives

- Identify a practical food-price information problem.
- Establish a consistent structure for food-price records.
- Prepare data for analysis through quality checks and cleaning.
- Explore commodity prices over time.
- Compare prices across selected states and markets.
- Calculate and rank price variation using statistical methods.
- Develop an interactive dashboard for exploring analytical results.
- Provide a shopping-cost calculation feature.
- Establish a foundation for future integration of verified food-price data.

---

6. Target Users

User group| Potential benefit
Households and consumers| Explore price differences and estimate shopping costs.
Food retailers and traders| Compare sourcing markets and review price trends.
Restaurants and caterers| Support ingredient-cost planning.
Distributors and bulk buyers| Review market-level price differences.
Researchers and analysts| Explore historical patterns in available price records.
Agricultural organisations| Access structured information for analysis, subject to data quality and coverage.

These are intended user groups. Their willingness to use or pay for the platform must be validated through interviews, surveys or product testing.

---

7. Research and Problem-Definition Process

The project follows a problem-first approach rather than beginning with a dashboard or technology choice.

Step 1: Identify the sector and practical challenge

The team selected agriculture and food-price information as the project area.

The initial challenge was that food prices vary across locations and over time, while users may find it difficult to compare the information consistently.

Output: Selection of the agriculture sector and definition of the initial problem.

Step 2: Define the users and their needs

The team considered who could benefit from better food-price information and the decisions they might make.

Examples include:

- A household estimating the cost of a shopping list.
- A retailer comparing two potential sourcing markets.
- A restaurant reviewing ingredient-cost changes.
- An analyst identifying commodities with high price variation.

Output: Identification of potential user groups and use cases.

Step 3: Translate the problem into analytical questions

The team converted the problem into questions that data analysis could help answer:

- How does the recorded price of each commodity change over time?
- How do prices for the same commodity differ across selected states?
- Which commodities show the greatest variation in the available records?
- How do prices differ between markets within a state?
- What is the estimated cost of a selected shopping basket using the latest available prices?

The broader research question is:

How do food prices vary across commodities, markets and time in Nigeria, and how can historical price information support better-informed purchasing and planning decisions?

Output: Research questions and proposed analytical direction.

Step 4: Identify the required data

To answer these questions, the team identified the information needed for each price observation:

- Commodity name.
- State.
- Market.
- Observation date.
- Price.
- Currency.
- Unit of measurement.
- Data source.
- Data-status information.

Output: Initial data requirements and proposed dataset structure.

Step 5: Investigate potential data sources

The team investigated the World Bank's Nigeria monthly food-price data catalogue as a potential source of historical price information.

The source catalogue provides information about the dataset's coverage and methodology. However, the actual source CSV could not be retrieved during the initial preparation of the prototype.

Rather than inventing figures and presenting them as official data, the team proceeded with a clearly labelled synthetic dataset.

Output: A data-source investigation and a synthetic alternative for prototype development.

World Bank catalogue: https://microdata.worldbank.org/catalog/4503

Step 6: Generate a demonstration dataset

A synthetic dataset was created to allow the team to begin developing its data workflow and dashboard while real-data access is being established.

The dataset contains:

- 47,800 records.
- 10 Nigerian states/FCT.
- 20 illustrative markets.
- 10 food commodities.
- Monthly records from January 2007 to November 2026.

Output: FoodPrice NG synthetic Excel dataset.

Step 7: Prepare the data for analysis

The dataset was organised into structured columns and supporting lookup sheets.

The team identified the need to check missing values, duplicate records, invalid prices, date formats, units and data-status labels.

Output: Structured demonstration dataset and Python preparation workflow.

Step 8: Conduct exploratory data analysis

The team designed analyses to examine commodity summaries, price trends, state comparisons, market differences and price volatility.

Output: Analytical tables, charts and summary metrics.

Step 9: Design the dashboard

The analytical requirements were translated into a dashboard concept with filters, summary cards, trend charts, geographic views, volatility rankings and a shopping-cost calculator.

Output: FoodPrice NG dashboard mockup.

Step 10: Develop the application prototype

A Streamlit starter application was prepared to load the Excel dataset and display interactive charts and filters.

Output: Local dashboard prototype.

Step 11: Test and validate the application

The next development stage involves testing the dashboard filters, validating calculations, reviewing units, checking missing-data behaviour and confirming that all simulated figures are clearly labelled.

Output: Tested MVP and documented issues.

Step 12: Prepare for real-data integration

The final step is to replace the synthetic dataset with verified price observations after confirming source access, documentation, methodology, licensing, variable definitions and coverage.

Output: A pathway towards a reliable, data-backed platform.

---

8. Data Acquisition and Dataset Design

Intended real-data source

The team investigated the World Bank Nigeria monthly food-price data catalogue as a potential source.

Before integrating any downloaded release, the team must review:

- Dataset version.
- Data dictionary.
- Variable definitions.
- Price units and currency.
- Geographic coverage.
- Methodology.
- Missing-data treatment.
- Reuse and attribution conditions.

The current workbook is not downloaded World Bank data. It is synthetic demonstration data created for this project.

Current dataset overview

Attribute| Description
Dataset name| FoodPrice NG Synthetic Monthly Food Price Dataset
Period represented| January 2007 – November 2026
Geographic coverage| 10 states/FCT
Markets| 20 illustrative markets
Commodities| 10
Records| 47,800
Frequency| Monthly
Currency| Nigerian naira (NGN)
Data status| SIMULATED

Commodities included

1. Rice (local)
2. Maize (white)
3. Beans (brown)
4. Garri (white)
5. Yam
6. Onion
7. Tomato
8. Palm oil
9. Beef
10. Millet

Geographic coverage

Lagos, Oyo, Kano, Kaduna, Enugu, Anambra, Rivers, Abia, Ogun and the Federal Capital Territory.

The market names are illustrative prototype entries and should be checked against verified market data before production use.

Synthetic data generation methodology

The demonstration records were generated programmatically using:

- Illustrative baseline prices for each commodity.
- A long-term nominal growth pattern.
- A repeating monthly seasonal component.
- State-level adjustment factors.
- Market-level adjustment factors.
- Random variation to make the data useful for testing charts and analytical workflows.

These assumptions create realistic-looking variation for software demonstration. They are not measured Nigerian price movements and must not be used to make factual claims about historical food prices.

---

9. Data Preparation and Quality Checks

Data preparation is necessary because inconsistent records can produce misleading comparisons and calculations.

The project uses Python and Pandas for data handling.

9.1 Data loading

The Excel workbook contains separate sheets for:

- Monthly Price Data.
- Commodity Lookup.
- Market Lookup.
- Data Dictionary.
- Read Me.

The analysis primarily uses the Monthly Price Data sheet.

9.2 Data type conversion

The workflow converts:

- "price_date" into a date format.
- "price_ngn" into a numeric field.

Year and month remain available for time-based grouping.

9.3 Missing-value checks

The team checks for missing values in essential fields, including:

- Date.
- State.
- Market.
- Commodity.
- Unit.
- Price.

Missing values should be investigated before they are excluded from calculations.

9.4 Duplicate checks

A candidate record key is:

"price_date + state + market + commodity"

Duplicate keys should be investigated. A duplicate should not automatically be deleted if the original source legitimately contains multiple observations or different price definitions.

9.5 Price and unit validation

The workflow should:

- Confirm that prices are numeric.
- Investigate zero or negative values.
- Confirm that units are consistently defined.
- Avoid comparing different package sizes as though they were equivalent.
- Preserve original source values and document transformations.

9.6 Data provenance

Every real record should retain information about its source, observation date, import date and status where available.

The current prototype labels every record "SIMULATED".

Future data should distinguish observed, estimated, interpolated, forecast and other statuses according to the actual source documentation.

---

10. Exploratory Data Analysis

Exploratory Data Analysis (EDA) helps the team understand the structure and behaviour of the available records before building the final dashboard.

Commodity-level analysis

- Average price by commodity.
- Minimum and maximum recorded price.
- Number of available records.
- Monthly price movement.

Geographic analysis

- Average price by state.
- Average price by market.
- Differences between markets for the same commodity.

Time-based analysis

- Monthly trends.
- Changes over selected periods.
- Year-on-year comparisons where appropriate.
- Seasonal patterns, only where data coverage supports a defensible analysis.

All analyses should state the number of observations, selected date range and units used.

---

11. Analytics and Calculations

11.1 Average price

For a selected commodity, market and period:

"Average price = Sum of valid prices / Number of valid observations"

The grouping dimensions must be stated. An average across all markets is not the same as an average for one market.

11.2 Percentage price change

"Percentage change = ((Ending price - Starting price) / Starting price) × 100"

Comparisons should use the same commodity, market, unit and comparable periods.

11.3 Price volatility

The prototype uses the coefficient of variation (CV):

"CV (%) = (Standard deviation / Mean price) × 100"

A higher CV indicates greater variation relative to the mean within the selected observations.

CV does not explain the causes of price changes. It can also be affected by the time window, missing observations, outliers and changes in data collection methods.

11.4 Market comparison

Market comparisons should hold the commodity, unit and time period constant.

Comparing different package sizes or different commodity definitions can produce misleading results.

11.5 Shopping-cost calculation

"Estimated total = Selected price × Quantity"

The quantity must use the same reference unit as the price.

For example, if the dataset price is for a 50 kg bag, the quantity must be entered in 50 kg bags. It must not be described as a price per kilogram unless the value has first been correctly converted.

11.6 Forecasting

Forecasting is a potential future feature, not a validated capability of the current prototype.

Before forecasts are published, the team should:

- Use verified historical data with adequate coverage.
- Establish a suitable baseline model.
- Split training and testing data chronologically.
- Compare models using appropriate error metrics.
- Check performance across commodities and markets.
- Display forecast horizons and uncertainty intervals.
- Clearly distinguish forecasts from observed or estimated prices.

A forecast is an estimate, not a guarantee.

---

12. Dashboard Design and Features

The dashboard concept uses a clean green and navy visual identity.

12.1 Dashboard filters

Users can filter by:

- Date range.
- State.
- Market.
- Commodity.

All charts and summary metrics should respond consistently to the selected filters.

12.2 Summary metrics

Potential summary cards include:

- Average price for the latest selected period.
- Number of markets represented.
- Number of commodities selected.
- Latest available observation date.

The definition of each metric should be visible or documented.

12.3 Commodity price trends

A line chart displays monthly average prices for selected commodities.

Users can compare trends and identify periods of increase or decrease in the available records.

12.4 State comparison

A bar chart compares the average price of a selected commodity across states.

The comparison should use the same unit and period.

12.5 Nigeria market overview

A map-based view provides geographic context for selected market or state records.

The current prototype uses approximate state-centre markers for visual orientation. It is not an accurate market-location map or a state-boundary choropleth.

A production version should use verified coordinates and a reliable Nigeria state-boundary GeoJSON source.

12.6 Price volatility ranking

A ranking displays commodities by coefficient of variation.

The selected period and calculation method should be documented.

12.7 Shopping-cost calculator

Users select a commodity and quantity to calculate an illustrative cost based on the selected price reference and its unit.

12.8 Data-status notice

The dashboard must display a prominent notice whenever synthetic or otherwise non-observed data is being used.

The prototype notice is:

SIMULATED DEMONSTRATION DATA — NOT ACTUAL MARKET PRICES.

---

13. Technology Stack

Technology| Purpose
Python| Main programming language
Jupyter Notebook| Interactive data exploration and analysis
Pandas| Data loading, cleaning, grouping and transformation
NumPy| Numerical operations and calculations
Matplotlib| Static visualisation
Plotly| Interactive charts
OpenPyXL| Excel workbook reading and writing
Streamlit| Interactive dashboard interface
Excel| Initial dataset storage and review

Why these technologies?

These tools provide a practical Python-based workflow for a prototype.

Jupyter supports transparent, step-by-step analysis, while Streamlit allows the team to present selected analyses through an interactive interface.

A database and API can be introduced as the product moves beyond a local prototype.

---

14. Project Workflow: From Problem to Prototype

The development process can be summarised in the following stages.

Stage| Activity| Output
1| Problem identification| Problem statement
2| User and use-case definition| Target users and use cases
3| Research questions and data requirements| Data requirements
4| Data-source investigation| Potential source documentation
5| Synthetic data generation| Excel demonstration dataset
6| Data inspection and preparation| Python data workflow
7| Exploratory analysis| Analytical tables and charts
8| Dashboard design| Dashboard concept
9| Application development| Streamlit prototype
10| Testing and validation| Tested MVP and issue log
11| Real-data integration planning| Verified-data integration plan

This process allows the team to build and test the product structure without misrepresenting synthetic data as real observations.

---

15. Recommended Repository Structure

FoodPriceNG/
│
├── README.md
├── requirements.txt
│
├── data/
│   ├── raw/
│   │   └── FoodPrice_NG_Synthetic_Demo_Data_2007_2026.xlsx
│   └── processed/
│
├── notebooks/
│   └── FoodPriceNG_Jupyter_Analysis_Guide.ipynb
│
├── app/
│   └── app.py
│
├── reports/
│   └── analysis_outputs/
│
└── docs/
    ├── data_dictionary.md
    └── methodology.md

This is a recommended structure. The current starter package may use a simpler folder arrangement; the team can reorganise it as the project grows.

Do not commit passwords, API keys, private credentials or sensitive user data to a public repository.

---

16. Installation and Setup

Requirements

- Python 3.10 or newer.
- Internet access for initial package installation.
- FoodPrice NG Excel workbook.
- A terminal or Command Prompt.

Step 1: Create the project folder

Create a folder named "FoodPriceNG" and place the project files inside it.

Step 2: Open a terminal

On Windows, open the folder, click the address bar, type "cmd" and press Enter.

Step 3: Create a virtual environment

py -m venv .venv

This creates an isolated Python environment for the project.

Step 4: Activate the environment

.venv\Scripts\activate

The terminal should display "(.venv)" when the environment is active.

Step 5: Install dependencies

pip install -r requirements.txt

For the Jupyter analysis notebook, install any additional packages that are not already included:

pip install notebook pandas numpy openpyxl matplotlib plotly

---

17. Running the Jupyter Notebook

Jupyter is used for the data team's analysis and experimentation.

1. Ensure the Excel workbook and notebook are accessible from the same working folder, or update the notebook's file path.
2. Activate the virtual environment.
3. Start Jupyter:

py -m notebook

4. Open "FoodPriceNG_Jupyter_Analysis_Guide.ipynb" in the browser.
5. Run the notebook cells in order using "Shift + Enter".

Notebook activities

The prepared notebook demonstrates how to:

- Import Python libraries.
- Load the Excel workbook.
- Inspect the dataset.
- Check missing values and duplicate keys.
- Summarise prices by commodity.
- Compare states and markets.
- Plot monthly price trends.
- Calculate coefficient of variation.
- Calculate a sample shopping cost.
- Export summary tables to Excel.

The notebook is an analysis guide and should be extended with additional checks and questions as the team learns more about the data.

---

18. Running the Streamlit Dashboard

1. Open a terminal in the project folder.
2. Activate the virtual environment:

.venv\Scripts\activate

3. Install the dashboard requirements:

pip install -r requirements.txt

4. Ensure the Excel workbook is in the location expected by "app.py", or upload it through the dashboard's file uploader.
5. Start Streamlit:

streamlit run app.py

6. Open the local address shown in the terminal, usually:

http://localhost:8501

The dashboard should display the filters, metrics, charts and calculator.

---

19. Dataset Dictionary

The current "Monthly Price Data" sheet contains the following fields:

Field| Description
"price_date"| First day of the month represented by the record
"year"| Calendar year
"month"| Calendar month, 1–12
"state"| State or FCT in the synthetic sample
"market"| Illustrative market name
"commodity"| Food commodity
"unit"| Reference unit for the commodity
"price_ngn"| Simulated price in Nigerian naira for the stated unit
"currency"| Currency code; NGN means Nigerian naira
"data_status"| "SIMULATED" for every row in the current prototype
"source_type"| Identifies the records as synthetic demonstration data

Related workbook sheets

- Read Me: Coverage and limitations.
- Monthly Price Data: Main records.
- Commodity Lookup: Commodity names, units and illustrative baseline values.
- Market Lookup: Illustrative market identifiers and locations.
- Data Dictionary: Field names, types and definitions.

---

20. Current Scope and Limitations

The current prototype demonstrates a workflow and product concept. It should not be mistaken for a live price intelligence service.

Data limitations

- All current price records are synthetic.
- Market and state values are illustrative prototype entries.
- Generated trends and price movements are based on assumptions, not measured historical events.
- The dataset does not establish the causes of price movements.
- It does not provide verified current market prices.

Analytical limitations

- Average prices can hide differences between markets and observation counts.
- Price comparisons are meaningful only when commodity definitions, units and periods are comparable.
- Coefficient of variation is a descriptive measure, not an explanation of price changes.
- The current prototype does not provide validated forecasts.

Dashboard limitations

- The current market map uses approximate state-centre coordinates.
- The prototype reads from an Excel workbook rather than a production database.
- It does not yet have user accounts, role-based administration, automated scheduled data imports or production monitoring.
- The shopping calculator is a demonstration and should not be used for actual purchasing decisions.

---

21. Future Development Roadmap

Phase 1: Complete the prototype

- Run the Jupyter notebook.
- Review and validate calculations.
- Test dashboard filters and visualisations.
- Improve unit labels and metric definitions.
- Document known issues.

Phase 2: Integrate verified data

- Obtain an authorised and documented data source.
- Confirm source licensing and attribution requirements.
- Review the source's data dictionary and methodology.
- Map source fields to the FoodPrice NG schema.
- Preserve source names, observation dates, units and data-status fields.
- Build repeatable import and validation routines.

Phase 3: Build a robust data platform

- Introduce a relational database.
- Develop ingestion and update pipelines.
- Add data-quality reports and import logs.
- Create documented analytics API endpoints.
- Add secure administration and access controls.

Phase 4: Improve analytics

- Add comparable unit conversions.
- Add carefully defined price-change metrics.
- Improve market and state visualisations using verified geographic data.
- Test seasonal analysis where the dataset supports it.
- Develop and evaluate forecasting models only after suitable real data is available.

Phase 5: Product testing and deployment

- Interview potential users.
- Test whether dashboard information supports real decisions.
- Gather usability feedback.
- Test performance and security.
- Deploy the application to a suitable hosting environment.
- Establish monitoring, backups and a data-update schedule.

---

22. Team Responsibilities

A suggested division of work is:

Team function| Responsibilities
Data team| Define data requirements, inspect and clean data, conduct EDA, calculate analytics and validate results.
Software developer| Build the application, database, ingestion pipeline, API and dashboard integration.
Documentation and product communication| Maintain project documentation, explain the product, coordinate feedback and prepare presentations.
Whole team| Agree on scope, review assumptions, test the product and document decisions.

Responsibilities should be agreed by the team and updated as the project develops.

---

23. Expected Project Outcomes

At the prototype stage, the expected deliverables are:

1. A documented food-price problem and proposed solution.
2. A structured demonstration dataset.
3. A repeatable Jupyter analysis workflow.
4. Commodity, state and market comparison outputs.
5. A volatility analysis demonstration.
6. A dashboard prototype with filters and charts.
7. A shopping-cost calculator demonstration.
8. A documented plan for integrating verified data.

The project should be evaluated on the quality of its data workflow, clarity of its analysis, usability of the product and reliability of its documentation—not on synthetic results being interpreted as real-world findings.

---

24. Ethical Use, Attribution and Data Governance

FoodPrice NG should follow these principles as it develops:

- Clearly distinguish observed, estimated, interpolated, synthetic and forecast values.
- Never present synthetic values as actual market prices.
- Preserve source attribution and original source fields.
- Review the licence and reuse terms for every real dataset.
- Avoid implying that a source organisation endorses FoodPrice NG.
- Document data transformations and assumptions.
- Protect credentials and any personal or commercially sensitive information.
- Avoid making causal claims without appropriate supporting data.
- Explain uncertainty and data coverage to users.

If World Bank data is integrated, follow the specific catalogue terms and attribution requirements associated with the downloaded dataset.

---

25. Conclusion

FoodPrice NG was developed around a practical information challenge: making food-price data easier to organise, compare and understand across Nigerian markets.

The project process begins with defining the problem and intended users, translates the problem into data requirements, prepares a structured dataset, applies analytical methods and presents the outputs through an interactive dashboard.

The current synthetic dataset allows the team to develop and test this workflow while real-data access is being established. It provides a foundation for the next stage: integrating verified price information, strengthening data quality, validating the analytics and testing the platform with potential users.

The long-term goal is to build a reliable and accessible food-price intelligence tool that helps users make better-informed decisions.

---

Project: FoodPrice NG
Category: Agriculture / Data Analytics / Business Intelligence
Current stage: Prototype development
Current data status: Synthetic demonstration data
Core tools: Python, Jupyter Notebook, Pandas, Plotly, Streamlit and Excel
