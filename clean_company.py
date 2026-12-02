import pandas as pd

df = pd.read_csv("final_jobs.csv")

# Original naam ek naye column mein bachao
df["company_original"] = df["companyName"]

# Extra space hatao
df["companyName"] = df["companyName"].str.strip()

# Purana naam : naya naam
names = {
    "Hsbc": "HSBC",
}
df["companyName"] = df["companyName"].replace(names)

df.to_csv("final_jobs_clean.csv", index=False)
print(df["companyName"].value_counts().head(10))