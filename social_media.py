# Social Media Users Visualization (Bar + Pie)

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Sample dataset (in billions)
data = {
    "Platform": ["Facebook", "YouTube", "WhatsApp", "Instagram", "WeChat", "TikTok", "Telegram", "Twitter (X)"],
    "Users": [3.05, 2.50, 2.00, 2.00, 1.35, 1.60, 0.90, 0.60]  # billions
}

df = pd.DataFrame(data)

# ========== Bar Plot ==========
plt.figure(figsize=(10, 5))
sns.barplot(x="Platform", y="Users", data=df, palette="coolwarm")
plt.title("Social Media Platforms by Number of Users (Billions)", fontsize=14)
plt.ylabel("Users (in Billions)")
plt.xticks(rotation=30)
plt.show()

# ========== Pie Chart ==========
plt.figure(figsize=(8, 8))
plt.pie(df["Users"], labels=df["Platform"], autopct="%1.1f%%", startangle=140)
plt.title("Market Share of Social Media Platforms")
plt.show()
