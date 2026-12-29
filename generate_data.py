import os              # folder banane ke liye
import random          # random numbers
import pandas as pd    # table aur CSV

random.seed(42)        # har run par same data

services = ["Cleaning", "Filling", "Root Canal", "Braces", "Whitening"]
branches = ["Clifton", "Gulshan", "North Nazimabad"]

# patient kya deta hai, aur clinic ka kharcha (PKR)
prices = {"Cleaning": 4000, "Filling": 5000, "Root Canal": 18000,
          "Braces": 150000, "Whitening": 20000}
service_cost = {"Cleaning": 900, "Filling": 1200, "Root Canal": 4500,
                "Braces": 55000, "Whitening": 6000}

# branch ke mahana kharche aur max patients
rent     = {"Clifton": 400000, "Gulshan": 300000, "North Nazimabad": 200000}
salaries = {"Clifton": 1100000, "Gulshan": 900000, "North Nazimabad": 700000}
capacity = {"Clifton": 260, "Gulshan": 220, "North Nazimabad": 180}

volume_rows = []
cost_rows = []

for year in [2024, 2025]:
    for m in range(1, 13):
        month = f"{year}-{m:02d}"
        for branch in branches:
            # branch ka kharcha: mahine mein ek line
            cost_rows.append([month, branch, rent[branch],
                              salaries[branch], capacity[branch]])
            for service in services:
                patients = random.randint(10, 50)
                revenue = patients * prices[service]
                volume_rows.append([month, branch, service, patients, revenue])

# services ki table
service_rows = []
for service in services:
    service_rows.append([service, prices[service], service_cost[service]])


volumes_df = pd.DataFrame(volume_rows, columns=["month", "branch", "service", "patients", "revenue"])
services_df = pd.DataFrame(service_rows, columns=["service", "price", "cost_per_patient"])
costs_df = pd.DataFrame(cost_rows, columns=["month", "branch", "rent", "salaries", "capacity_patients"])

os.makedirs("data", exist_ok=True)
volumes_df.to_csv("data/monthly_volumes.csv", index=False)
services_df.to_csv("data/services.csv", index=False)
costs_df.to_csv("data/monthly_costs.csv", index=False)

print(volumes_df.shape, services_df.shape, costs_df.shape)