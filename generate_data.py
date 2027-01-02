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

# farz ki hui elasticity (asli nahi) aur normal price par patients
true_elasticity = {"Cleaning": -0.8, "Filling": -0.5, "Root Canal": -0.3,
                   "Braces": -1.2, "Whitening": -1.5}
base_patients = {"Cleaning": 45, "Filling": 35, "Root Canal": 20,
                 "Braces": 8, "Whitening": 15}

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
                # price 15% tak upar ya neeche
                change = random.uniform(0.85, 1.15)
                price = round(prices[service] * change)

                # price barhe to patients kam (thora random farq bhi)
                noise = random.uniform(0.90, 1.10)
                patients = round(base_patients[service]
                                 * change ** true_elasticity[service] * noise)

                revenue = price * patients
                volume_rows.append([month, branch, service, price, patients, revenue])

# cleaning practice ke liye jaan boojh kar kharab rows
volume_rows[5][4] = None               # patients gayab
volume_rows[5][5] = None               # revenue gayab
volume_rows[20][3] = -4000             # ghalat price
volume_rows.append(volume_rows[10])    # duplicate row

# services ki table
service_rows = []
for service in services:
    service_rows.append([service, prices[service], service_cost[service]])

volumes_df = pd.DataFrame(volume_rows, columns=["month", "branch", "service", "price", "patients", "revenue"])
services_df = pd.DataFrame(service_rows, columns=["service", "price", "cost_per_patient"])
costs_df = pd.DataFrame(cost_rows, columns=["month", "branch", "rent", "salaries", "capacity_patients"])

os.makedirs("data", exist_ok=True)
volumes_df.to_csv("data/monthly_volumes.csv", index=False)
services_df.to_csv("data/services.csv", index=False)
costs_df.to_csv("data/monthly_costs.csv", index=False)

print(volumes_df.shape, services_df.shape, costs_df.shape)