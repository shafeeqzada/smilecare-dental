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