import pandas as pd

# Cleaned file kholo
df = pd.read_csv("clean_jobs.csv")

# Sirf marked jobs lo
marked = df[df["possible_duplicate"] == True].copy()
print("Marked jobs:", len(marked))

# Description ko compare karne ke liye small letters karo
marked["desc"] = marked["jobDescription"].str.lower().str.strip()

# Title, company, location aur description, chaaron same?
cols = ["title", "companyName", "location", "desc"]
marked["same_description"] = marked.duplicated(subset=cols, keep=False)

print("Same description wali rows:", marked["same_description"].sum())

# Result dekho
show = ["jobId", "companyName", "location", "same_description"]
print(marked[show].sort_values("companyName").to_string(index=False))



# Compare karne ke liye description saaf karo
df["desc"] = df["jobDescription"].str.lower().str.strip()

# Same group mein se pehli row rakho
final = df.drop_duplicates(subset=cols + ["desc"])

# Extra columns hatao
final = final.drop(columns=["desc", "possible_duplicate"])

print("\nFinal jobs:", len(final))
print(final["role"].value_counts())

# Nayi file save karo
final.to_csv("final_jobs.csv", index=False)