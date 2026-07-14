import pandas as pd

df = pd.read_csv("dataset\supplychain.csv")

df.to_json(
    "supplychain.json",
    orient="records",   
    indent=4           
)

print("CSV u konvertua me sukses")