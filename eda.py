import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("images", exist_ok=True)

# 1. Load (this file uses ; as the separator)
df = pd.read_csv("student-mat.csv", sep=";")

# 2. Understand
print(df.shape)
print(df.head())
df.info()
print(df.describe())

# 3. Clean
print("Missing values:", df.isnull().sum().sum())
print("Duplicate rows:", df.duplicated().sum())
df = df.drop_duplicates()

# 4. Analyse (G3 = final grade, 0 to 20)
df["result"] = np.where(df["G3"] >= 10, "Pass", "Fail")
print("Mean grade:", np.mean(df["G3"]))
print("Median grade:", np.median(df["G3"]))
print(df["result"].value_counts())
print(df.groupby("studytime")["G3"].mean())
print(df.groupby("sex")["G3"].mean())
print(df.corr(numeric_only=True)["G3"].sort_values())

# 5. Visualise
def save(name, title, xlabel, ylabel):
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.tight_layout()
    plt.savefig(f"images/{name}.png")
    plt.close()

plt.hist(df["G3"], bins=range(0, 22), edgecolor="black")
save("grade_distribution", "Final Grades", "Grade", "Students")

df.groupby("studytime")["G3"].mean().plot(kind="bar")
save("studytime", "Study Time vs Grade", "Study time (1 = low, 4 = high)", "Average grade")

df.groupby("failures")["G3"].mean().plot(kind="bar")
save("failures", "Past Failures vs Grade", "Past failures", "Average grade")

plt.scatter(df["absences"], df["G3"], alpha=0.5)
save("absences", "Absences vs Grade", "Absences", "Grade")
print(df.groupby("internet")["G3"].mean())
print((df["G3"]==0).sum())
print(df[df["G3"]>0]["G3"].mean())