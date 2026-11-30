
import pandas as pd
n = int(input())

data = []

for i in range(n):
    category, value = input().split()
    data.append([category, value])


df = pd.DataFrame(data, columns=["Category", "Value"])


df["Value"] = pd.to_numeric(df["Value"], errors="coerce")


missing_count = df["Value"].isnull().sum()


df["Value"] = df.groupby("Category")["Value"].transform(
    lambda x: x.fillna(x.mean())
)


print("Missing Values Filled:", missing_count)


print("Category Averages:")

averages = df.groupby("Category")["Value"].mean()

for category, avg in averages.sort_index().items():
    print(f"{category}: {avg:.2f}")


df.to_csv("cleaned_data.csv", index=False)

print("Cleaned data saved to cleaned_data.csv")
