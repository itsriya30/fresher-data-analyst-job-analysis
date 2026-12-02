import pandas as pd

df = pd.read_csv("fresher_analyst_jobs.csv")

print("Rows, Columns:", df.shape)
print(df.columns.tolist())

print("\nMissing values:")
print(df.isna().sum())

print("\nDuplicate jobId:", df["jobId"].dropna().duplicated().sum())

cols = ["title", "companyName", "location"]
print("Possible duplicate jobs:", df.duplicated(subset=cols).sum())