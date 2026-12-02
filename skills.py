import pandas as pd

df = pd.read_csv("clean_jobs.csv")

# Sirf Data Analyst jobs lo
da = df[df["role"] == "Data Analyst"].copy()

# Sab small letters karo
da["skill"] = da["tagsAndSkills"].str.lower()

# Comma se skills alag karo
da["skill"] = da["skill"].str.split(",")

# Har skill ko alag row mein rakho
skills = da.explode("skill")

# Aage-peeche ka extra space hatao
skills["skill"] = skills["skill"].str.strip()

# Ek job mein same skill ek hi baar gino
skills = skills.drop_duplicates(subset=["jobId", "skill"])

# Top 20 skills
top = skills["skill"].value_counts().head(20)
print(top)

# File mein save karo
top.to_csv("top_skills.csv")