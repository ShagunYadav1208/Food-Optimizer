import pandas as pd

sheet_id = '1B3m9PxHMx4CKvrgvN5VPa9clphj7kxeKw8mF_I9mOg4'

df = pd.read_csv(f"https://docs.google.com/spreadsheets/d/{sheet_id}/export?format=csv")
print(df)
df['Name'][0] = "Shagun Yadav"
print(df)
df.to_csv(f"https://docs.google.com/spreadsheets/d/{sheet_id}/export?format=csv")
df = pd.read_csv(f"https://docs.google.com/spreadsheets/d/{sheet_id}/edit?usp=sharing")
print(df)