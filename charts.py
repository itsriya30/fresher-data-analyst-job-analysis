import pandas as pd
import matplotlib.pyplot as plt

# Chart 1: Top skills
skills = pd.read_csv("top_skills_clean.csv")
skills = skills[skills["jobs"] >= 4]
skills = skills.sort_values("percent")

plt.figure(figsize=(10, 6))
bars = plt.barh(skills["skill"], skills["percent"])
plt.bar_label(bars, fmt="%.1f%%", padding=3)
plt.title("Skills tagged in 4+ Data Analyst jobs (sample: 48)")
plt.xlabel("% of jobs")
plt.xlim(0, 40)
plt.tight_layout()
plt.savefig("top_skills.png", dpi=200)
plt.close()

# Chart 2: Role ki ginti
df = pd.read_csv("final_jobs.csv")
roles = df["role"].value_counts()

plt.figure(figsize=(7, 5))
bars = plt.bar(roles.index, roles.values)
plt.bar_label(bars)
plt.title("Jobs by role (filtered sample: 103)")
plt.ylabel("Number of jobs")
plt.tight_layout()
plt.savefig("job_roles.png", dpi=200)
plt.close()

print("Dono charts ban gaye!")