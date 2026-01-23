import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("./top_250_crypto_20251222.csv")

df = df.drop(columns=["last_updated"])
df = df.drop_duplicates()

df["Volume_MarketCap_Ratio"] = df["total_volume"] / df["market_cap"]
df["symbol"] = df["symbol"].str.upper()

# pie chart for market cap
df = df.sort_values("market_cap", ascending=False)

""" top_x = 5
top_df = df.head(top_x)

other_value = df.iloc[top_x:]["market_cap"].sum()
values = list(top_df["market_cap"]) + [other_value]
labels = list(top_df["symbol"]) + ["others"]

plt.figure(figsize=(9, 9))
plt.pie(values,
        labels=labels,
        autopct="%1.1f%%",
        startangle=90)
plt.title("Top 5 Coins ranked by Market Cap")
plt.show() """

""" total_mcap = df["market_cap"].sum()

top_10_value = df.iloc[:10]["market_cap"].sum()
top_10_value_calculated = (top_10_value / total_mcap) * 100

top_50_value = df.iloc[:50]["market_cap"].sum()
top_50_value_calculated = (top_50_value / total_mcap) * 100

bottom_200_value = df.iloc[50:]["market_cap"].sum()
bottom_200_value_calculated = (bottom_200_value / total_mcap) * 100

categories = ["Top 10", "Top 50", "Bottom 200"]
values = [top_10_value_calculated, top_50_value_calculated, bottom_200_value_calculated]

plt.figure(figsize=(7, 7))
plt.bar(categories, values)
plt.title("Market Cap Distribution by Rankings")‚
plt.ylabel("Percentage of Total Market Cap")
plt.yticks(range(0, 101, 5))
plt.show() """