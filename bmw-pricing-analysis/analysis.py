"""BMW sales 2010-2024: does price affect sales volume?"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import statsmodels.formula.api as smf

URL = ("https://raw.githubusercontent.com/mirjamol-data/BMW-Sales-Data-Analysis/"
       "main/BMW_sales_data_2010-2024.csv")
IMAGES = Path(__file__).parent / "images"
IMAGES.mkdir(exist_ok=True)


def car_class(model):
    if model.startswith("X"):
        return "SUV"
    if model.startswith("M"):
        return "Performance"
    if model.startswith("i"):
        return "Electric/Hybrid"
    return "Sedan"


def save_bar(data, column, filename):
    totals = data.groupby(column)["Sales_Volume"].sum().sort_values(ascending=False)
    plt.figure(figsize=(8, 5))
    sns.barplot(x=totals.index, y=totals.values / 1e6)
    plt.title(f"Sales volume by {column}")
    plt.ylabel("Units (millions)")
    plt.tight_layout()
    plt.savefig(IMAGES / filename, dpi=120)
    plt.close()
    print("\n", totals)


df = pd.read_csv(URL)
print("Rows, columns:", df.shape)
print("Missing values:", df.isnull().sum().sum())
print("Duplicate rows:", df.duplicated().sum())

df["Class"] = df["Model"].apply(car_class)
save_bar(df, "Class", "sales_by_class.png")
save_bar(df, "Region", "sales_by_region.png")

print("\nPrice elasticity (log-log regression)")
for name, group in df.groupby("Class"):
    model = smf.ols(
        "np.log(Sales_Volume) ~ np.log(Price_USD) + Engine_Size_L + C(Region) + C(Year)",
        data=group,
    ).fit()
    print(f"{name:16} elasticity={model.params['np.log(Price_USD)']:.3f} "
          f"p={model.pvalues['np.log(Price_USD)']:.2f} R2={model.rsquared:.4f}")
