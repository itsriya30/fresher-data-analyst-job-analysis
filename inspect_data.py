import pandas as pd

df = pd.read_csv("fresher_analyst_jobs.csv")
show = ["jobId", "title", "companyName", "location"]

# 1. Repeat jobId wali rows
print("SAME JOB ID")
same_id = df[df.duplicated(subset=["jobId"], keep=False)]
print(same_id[show].to_string())

# 2. Same title + company + location
print("\nPOSSIBLE DUPLICATES")
cols = ["title", "companyName", "location"]
same_job = df[df.duplicated(subset=cols, keep=False)]
print(same_job.sort_values(cols)[show].to_string())

# 3. Jahan experience khali hai
print("\nEXPERIENCE MISSING")
no_exp = df[df["experience"].isna()]
print(no_exp[["jobId", "title", "minimumExperience", "maximumExperience"]].to_string())

# 4. Salary column mein kya likha hai
print("\nSALARY VALUES")
print(df["salary"].value_counts().head(10))