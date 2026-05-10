import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Leer dataset
df = pd.read_csv("university_student_data.csv")

# Mostrar primeras filas
print(df.head())

# Mostrar columnas
print(df.columns)

# =========================
# RETENTION RATE OVER TIME
# =========================

retention = df.groupby("Year")["Retention Rate (%)"].mean().reset_index()

plt.figure(figsize=(8,5))

sns.lineplot(
    data=retention,
    x="Year",
    y="Retention Rate (%)",
    marker="o"
)

plt.title("Retention Rate Trends Over Time")
plt.xlabel("Year")
plt.ylabel("Retention Rate (%)")

plt.show()

# =========================
# SATISFACTION BY YEAR
# =========================

satisfaction = df.groupby("Year")["Student Satisfaction (%)"].mean().reset_index()

plt.figure(figsize=(8,5))

sns.barplot(
    data=satisfaction,
    x="Year",
    y="Student Satisfaction (%)"
)

plt.title("Student Satisfaction by Year")
plt.xlabel("Year")
plt.ylabel("Student Satisfaction (%)")

plt.show()

# =========================
# SPRING VS FALL
# =========================

term_compare = df.groupby("Term")["Retention Rate (%)"].mean().reset_index()

plt.figure(figsize=(6,5))

sns.barplot(
    data=term_compare,
    x="Term",
    y="Retention Rate (%)"
)

plt.title("Spring vs Fall Comparison")
plt.xlabel("Term")
plt.ylabel("Retention Rate (%)")

plt.show()

# =========================
# EXTRA GRAPH
# =========================

departments = [
    "Engineering Enrolled",
    "Business Enrolled",
    "Arts Enrolled",
    "Science Enrolled"
]

department_totals = df[departments].sum()

plt.figure(figsize=(8,5))

department_totals.plot(kind="pie", autopct='%1.1f%%')

plt.title("Enrollment Distribution by Department")
plt.ylabel("")

plt.show()