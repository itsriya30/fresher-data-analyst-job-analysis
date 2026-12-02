import pandas as pd

df = pd.read_csv("final_jobs.csv")
da = df[df["role"] == "Data Analyst"].copy()
total = len(da)
print("Data Analyst jobs:", total)

# Skills alag-alag rows mein karo
da["skill"] = da["tagsAndSkills"].str.lower().str.split(",")
skills = da.explode("skill")
skills["skill"] = skills["skill"].str.strip()

# Purana naam : naya naam
names = {
    "ms excel": "excel",
    "microsoft excel": "excel",
    "advanced excel": "excel",
    "powerbi": "power bi",
    "microsoft power bi": "power bi",
    "advanced sql": "sql",
}
skills["skill"] = skills["skill"].replace(names)

# Bahut general words hatao
general = ["data", "data analyst", "data analysis", "data analytics", "management"]
skills = skills[~skills["skill"].isin(general)]

# Ek job mein same skill ek hi baar
skills = skills.drop_duplicates(subset=["jobId", "skill"])

# Ginti aur percentage
result = skills["skill"].value_counts().head(15).reset_index()
result.columns = ["skill", "jobs"]
result["percent"] = (result["jobs"] / total * 100).round(1)

print(result.to_string(index=False))
result.to_csv("top_skills_clean.csv", index=False)