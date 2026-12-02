import pandas as pd

df = pd.read_excel("indian-job-market-dataset-2025.xlsx")
print("Total rows:", len(df))

title = df["title"].str.contains(
    r"data\s*analyst|business\s*analyst|\bbi\b.*analyst|business intelligence.*analyst",
    case=False, na=False)
fresher = pd.to_numeric(df["minimumExperience"], errors="coerce") <= 1

result = df[title & fresher]
print("Filtered rows:", len(result))
print(result["title"].value_counts().head(15))

result.to_csv("fresher_analyst_jobs.csv", index=False)