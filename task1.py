import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("API_SP.POP.TOTL_DS2_en_csv_v2_127039.csv", skiprows=4)
print(df.head())

# 1. HISTOGRAM (Distribution)

latest_year = '2020'  # You can change this year if needed

population_data = df[latest_year].dropna()

plt.figure()
sns.histplot(population_data, bins=20)
plt.title("Population Distribution (2020)")
plt.xlabel("Population")
plt.ylabel("Number of Countries")


# 2. BAR CHART (Top 10 Countries)

top10 = df[['Country Name', latest_year]].dropna()
top10 = top10.sort_values(by=latest_year, ascending=False).head(10)

plt.figure()
sns.barplot(x=latest_year, y='Country Name', data=top10)
plt.title("Top 10 Most Populated Countries (2020)")
plt.xlabel("Population")
plt.ylabel("Country")


plt.show()