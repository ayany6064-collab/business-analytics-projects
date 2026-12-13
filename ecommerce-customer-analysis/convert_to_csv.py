from pathlib import Path
import pandas as pd

folder = Path(__file__).parent
print("Reading Excel, please wait...")
sheets = pd.read_excel(folder / "online_retail_II.xlsx", sheet_name=None,
                       dtype={"Invoice": str, "StockCode": str})
df = pd.concat(sheets.values(), ignore_index=True)
df["Customer ID"] = df["Customer ID"].astype("Int64")
df.columns = ["INVOICE", "STOCKCODE", "DESCRIPTION", "QUANTITY",
              "INVOICEDATE", "PRICE", "CUSTOMER_ID", "COUNTRY"]
df.to_csv(folder / "online_retail.csv", index=False, date_format="%Y-%m-%d %H:%M:%S")
print("Done. Rows:", len(df))