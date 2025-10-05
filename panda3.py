import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('iris.csv')
df_cleaned = df.dropna()

plt.figure(figsize=(8, 5))
plt.plot(df_cleaned.index, df_cleaned['sepal_length'], label='Sepal Length')
plt.plot(df_cleaned.index, df_cleaned['petal_length'], label='Petal Length')
plt.title("Sepal vs Petal Length Over Index")
plt.xlabel("Index")
plt.ylabel("Length (cm)")
plt.legend()
plt.grid(True)
plt.show()

grouped = df_cleaned.groupby('species')['petal_length'].mean()
plt.figure(figsize=(6, 4))
grouped.plot(kind='bar', color='skyblue')
plt.title("Average Petal Length per Species")
plt.xlabel("Species")
plt.ylabel("Petal Length (cm)")
plt.xticks(rotation=0)
plt.grid(axis='y')
plt.show()

plt.figure(figsize=(6, 4))
sns.histplot(df_cleaned['sepal_width'], bins=10, kde=True, color='purple')
plt.title("Distribution of Sepal Width")
plt.xlabel("Sepal Width (cm)")
plt.ylabel("Frequency")
plt.show()

plt.figure(figsize=(7, 5))
sns.scatterplot(data=df_cleaned, x='sepal_length', y='petal_length', hue='species')
plt.title("Sepal Length vs Petal Length by Species")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Petal Length (cm)")
plt.legend(title='Species')
plt.grid(True)
plt.show()
