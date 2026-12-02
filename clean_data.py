import pandas as pd

# File kholo
df = pd.read_csv("fresher_analyst_jobs.csv")
print("Pehle:", len(df))

# Same jobId wali extra row hatao
df = df.drop_duplicates(subset="jobId")
print("Baad mein:", len(df))

# Milti-julti jobs ko mark karo (delete nahi)
cols = ["title", "companyName", "location"]
df["possible_duplicate"] = df.duplicated(subset=cols, keep=False)

# Har title dekhkar role batane wala function
def get_role(title):
    title = title.lower()      # sab small letters
    if "data analyst" in title:
        return "Data Analyst"
    elif "business analyst" in title:
        return "Business Analyst"
    else:
        return "Other"

# Function ko har title par chalao
df["role"] = df["title"].apply(get_role)

# Jahan salary nahi batayi, wahan salary numbers khali karo
hidden = df["salary"] == "Not disclosed"
df.loc[hidden, "minimumSalary"] = None
df.loc[hidden, "maximumSalary"] = None

# Result dekho
print(df["role"].value_counts())

# Nayi file save karo
df.to_csv("clean_jobs.csv", index=False)
print("Cleaning ho gayi!")