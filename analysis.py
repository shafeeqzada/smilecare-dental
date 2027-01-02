import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

df = pd.read_csv("data/monthly_volumes.csv")

print(df.shape)
print(df.isnull().sum())
print(df.duplicated().sum())
print(df.describe())


# ---- cleaning ----
report = []   # har change yahan likhenge

# 1. duplicate rows hatai
before = len(df)
df = df.drop_duplicates()
report.append(f"Duplicate rows removed: {before - len(df)}")

# 2. khali patients wali rows hatai
before = len(df)
df = df.dropna(subset=["patients"])
report.append(f"Rows with missing patients removed: {before - len(df)}")

# 3. zero ya minus price wali rows hatai
before = len(df)
df = df[df["price"] > 0]
report.append(f"Rows with wrong price removed: {before - len(df)}")

report.append(f"Final rows: {len(df)}")

# saaf data save karo
df.to_csv("data/clean_volumes.csv", index=False)

# report file banao
with open("cleaning_report.txt", "w") as file:
    for line in report:
        file.write(line + "\n")
        print(line)


results = []
for service in ["Cleaning", "Filling", "Root Canal", "Braces", "Whitening"]:
    data = df[df["service"]== service]

    X = np.log(data[["price"]])
    y = np.log(data["patients"])

    model = LinearRegression()
    model.fit(X, y)

    elasticity = model.coef_[0]
    r2 = model.score(X, y)

    results.append([service, round(elasticity, 2), round(r2,2), len(data)])

table = pd.DataFrame(results, columns = ["service", "elasticity", "r2", "rows"])
table.to_csv("elasticity_table.csv", index = False)
print(table)    

