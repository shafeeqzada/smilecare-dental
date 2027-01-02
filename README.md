# SmileCare Dental Clinic - Sample Data

All data is generated sample data. No real patient data is used.

It covers 3 branches, 5 services and 24 months (2024-2025).
See ASSUMPTIONS.md for prices, costs and capacity.

## How to run
    pip install pandas
    python generate_data.py

The fixed seed (42) gives the same data on every run.

## Files in data folder
- monthly_volumes.csv: patients and revenue
- services.csv: price and cost per service
- monthly_costs.csv: rent, salaries and capacity


## Task 2: Cleaning and price elasticity

Run after generating the data:

    pip install pandas numpy scikit-learn
    python analysis.py

**Cleaning:** duplicate rows, missing values and negative prices are removed. See cleaning_report.txt.

**Method:** for each service, a linear regression of log(patients) on log(price). The slope is the elasticity. Results are in elasticity_table.csv.

**Assumptions:** only price affects demand (besides random noise).

**Limits:**
- The data is simulated and the elasticities were set in the generator, so the regression only recovers a pattern we created. It is not a real clinic result.
- Each service has only about 72 rows.
- A low R² means the estimate is less reliable.
- Season, competitors and income are not included.