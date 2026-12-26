# =========================================================
# 1. IMPORT LIBRARIES
# =========================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import f_oneway, ttest_ind

# =========================================================
# 2. LOAD DATASET
# =========================================================

df = pd.read_csv("WA_Marketing-Campaign.csv")

# =========================================================
# 3. UNDERSTAND THE DATASET
# =========================================================

print(df.head())
print(df.shape)
print(df.columns)
df.info()
print(df.describe())

# =========================================================
# 4. DATA QUALITY CHECK
# =========================================================

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

# =========================================================
# 5. EXPLORE IMPORTANT VARIABLES
# =========================================================

print("\nUnique Promotions:")
print(df["Promotion"].unique())

print("\nUnique Weeks:")
print(df["week"].unique())

print("\nUnique Market Sizes:")
print(df["MarketSize"].unique())

print("\nMarket Size Distribution:")
print(df["MarketSize"].value_counts())

print("\nUnique Store Ages:")
print(df["AgeOfStore"].unique())

# =========================================================
# 6. AVERAGE SALES ANALYSIS
# =========================================================

# Average Sales by Promotion

promotion_sales = df.groupby("Promotion")["SalesInThousands"].mean()

print("\nAverage Sales by Promotion:")
print(promotion_sales)


# Average Sales by Market Size

market_sales = df.groupby("MarketSize")["SalesInThousands"].mean()
market_counts = df["MarketSize"].value_counts()

print("\nAverage Sales by Market Size:")
print(market_sales)


# Average Sales by Week

weekly_sales = df.groupby("week")["SalesInThousands"].mean()

print("\nAverage Sales by Week:")
print(weekly_sales)

# =========================================================
# 7. VISUALIZATION
# =========================================================

plt.figure(figsize=(7, 5))

ax = promotion_sales.plot(
    kind="bar",
    color=["#4C78A8", "#F58518", "#54A24B"]
)

plt.title("Average Sales by Promotion", fontsize=14, fontweight="bold")
plt.xlabel("Promotion")
plt.ylabel("Average Sales (in Thousands)")
plt.xticks(rotation=0)
plt.grid(axis="y", linestyle="--", alpha=0.3)

for container in ax.containers:
    ax.bar_label(container, fmt="%.2f")

plt.tight_layout()
plt.show()


# Average Sales by Market Size

plt.figure(figsize=(7, 5))

ax = market_sales.plot(
    kind="bar",
    color=["#4C78A8", "#F58518", "#54A24B"]
)

plt.title("Average Sales by Market Size", fontsize=14, fontweight="bold")
plt.xlabel("Market Size")
plt.ylabel("Average Sales (in Thousands)")
plt.xticks(rotation=0)
plt.grid(axis="y", linestyle="--", alpha=0.3)

for container in ax.containers:
    ax.bar_label(container, fmt="%.2f")

plt.tight_layout()
plt.show()


# Market Size Distribution

plt.figure(figsize=(6, 6))

plt.pie(
    market_counts,
    labels=market_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Market Size Distribution", fontsize=14, fontweight="bold")

plt.show()


# Average Sales by Week

plt.figure(figsize=(7, 5))

plt.plot(
    weekly_sales.index,
    weekly_sales.values,
    marker="o",
    linewidth=2
)

for x, y in zip(weekly_sales.index, weekly_sales.values):
    plt.text(x, y + 0.05, f"{y:.2f}", ha="center")

plt.title("Average Sales by Week", fontsize=14, fontweight="bold")
plt.xlabel("Week")
plt.ylabel("Average Sales (in Thousands)")
plt.grid(True, linestyle="--", alpha=0.3)

plt.tight_layout()
plt.show()
# =========================================================
# 8. BOX PLOT — PROMOTION 1 VS PROMOTION 2
# =========================================================

# =========================================================
# 8. BOX PLOT — PROMOTION 1 VS PROMOTION 2
# =========================================================

box_data = df[df["Promotion"].isin([1, 2])]

# Create figure
fig, ax = plt.subplots(figsize=(11, 7))

# Draw side-by-side box plots
sns.boxplot(
    data=box_data,
    x="Promotion",
    y="SalesInThousands",
    width=0.45,
    palette=["#4C78A8", "#F58518"],
    ax=ax
)

# ---------------------------------------------------------
# Calculate and display important values
# ---------------------------------------------------------

for position, promotion in enumerate([1, 2]):

    values = box_data[
        box_data["Promotion"] == promotion
    ]["SalesInThousands"]

    # Quartiles
    Q1 = values.quantile(0.25)
    median = values.quantile(0.50)
    Q3 = values.quantile(0.75)

    # IQR
    IQR = Q3 - Q1

    # Whisker limits
    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    # Actual whiskers
    lower_whisker = values[values >= lower_limit].min()
    upper_whisker = values[values <= upper_limit].max()

    # Outliers
    outliers = values[
        (values < lower_whisker) |
        (values > upper_whisker)
    ]

    # -----------------------------------------------------
    # Labels
    # -----------------------------------------------------

    ax.annotate(
        f"Q3 = {Q3:.2f}",
        xy=(position, Q3),
        xytext=(position + 0.18, Q3 + 3),
        arrowprops=dict(arrowstyle="->"),
        fontsize=9
    )

    ax.annotate(
        f"Median = {median:.2f}",
        xy=(position, median),
        xytext=(position + 0.18, median),
        arrowprops=dict(arrowstyle="->"),
        fontsize=9
    )

    ax.annotate(
        f"Q1 = {Q1:.2f}",
        xy=(position, Q1),
        xytext=(position + 0.18, Q1 - 3),
        arrowprops=dict(arrowstyle="->"),
        fontsize=9
    )

    ax.annotate(
        f"Upper Whisker = {upper_whisker:.2f}",
        xy=(position, upper_whisker),
        xytext=(position - 0.18, upper_whisker + 4),
        ha="right",
        arrowprops=dict(arrowstyle="->"),
        fontsize=9
    )

    ax.annotate(
        f"Lower Whisker = {lower_whisker:.2f}",
        xy=(position, lower_whisker),
        xytext=(position - 0.18, lower_whisker - 4),
        ha="right",
        arrowprops=dict(arrowstyle="->"),
        fontsize=9
    )

    # Show outlier information only if outliers exist
    if len(outliers) > 0:

        ax.annotate(
            f"Outliers\nMax = {outliers.max():.2f}",
            xy=(position, outliers.max()),
            xytext=(position + 0.25, outliers.max() + 3),
            arrowprops=dict(arrowstyle="->"),
            fontsize=9
        )


# ---------------------------------------------------------
# Titles and labels
# ---------------------------------------------------------

ax.set_title(
    "Sales Distribution: Promotion 1 vs Promotion 2",
    fontsize=15,
    fontweight="bold",
    pad=15
)

ax.set_xlabel(
    "Promotion",
    fontsize=11
)

ax.set_ylabel(
    "Sales (in Thousands)",
    fontsize=11
)

ax.set_xticklabels(
    ["Promotion 1", "Promotion 2"]
)

# Give annotations enough space
ax.set_ylim(10, 105)

# Grid
ax.grid(
    axis="y",
    linestyle="--",
    alpha=0.3
)

plt.tight_layout()

plt.show()

# =========================================================
# 9. ANOVA TEST
# =========================================================

promo1 = df[df['Promotion'] == 1]['SalesInThousands']
promo2 = df[df['Promotion'] == 2]['SalesInThousands']
promo3 = df[df['Promotion'] == 3]['SalesInThousands']

f_stat, anova_p_value = f_oneway(promo1, promo2, promo3)

print("\n--- ANOVA Test ---")
print("F-statistic:", f_stat)
print("p-value:", anova_p_value)

# =========================================================
# 10. T-TEST
# =========================================================

promotion_1 = df[df["Promotion"] == 1]["SalesInThousands"]
promotion_2 = df[df["Promotion"] == 2]["SalesInThousands"]

print("Promotion 1 sample size:", len(promotion_1))
print("Promotion 2 sample size:", len(promotion_2))

t_stat, ttest_p_value = ttest_ind(promotion_1, promotion_2)

print("\n--- T-Test ---")
print("t-statistic:", t_stat)
print("p-value:", ttest_p_value)

# =========================================================
# 11. STATISTICAL INTERPRETATION
# =========================================================

print("\n--- Statistical Interpretation ---")

# ANOVA interpretation

if anova_p_value < 0.05:
    print("ANOVA Result:")
    print("The p-value is less than 0.05.")
    print("Therefore, we reject the null hypothesis.")
    print("There is a statistically significant difference in mean sales among the three promotions.")
else:
    print("ANOVA Result:")
    print("The p-value is greater than 0.05.")
    print("Therefore, we fail to reject the null hypothesis.")
    print("There is no statistically significant difference in mean sales among the three promotions.")


# T-test interpretation

if ttest_p_value < 0.05:
    print("\nT-test Result:")
    print("The p-value is less than 0.05.")
    print("Therefore, we reject the null hypothesis.")
    print("There is a statistically significant difference in mean sales between Promotion 1 and Promotion 2.")
else:
    print("\nT-test Result:")
    print("The p-value is greater than 0.05.")
    print("Therefore, we fail to reject the null hypothesis.")
    print("There is no statistically significant difference in mean sales between Promotion 1 and Promotion 2.")

# =========================================================
# 12. FINAL FINDINGS
# =========================================================

print("\n--- Final Findings ---")

print("1. Promotion 1 has the highest average sales among the three promotions.")
print("2. Large markets have the highest average sales among the three market sizes.")
print("3. Average sales remained relatively stable across the four weeks.")
print("4. ANOVA shows a statistically significant difference in mean sales among the three promotions.")
print("5. The T-test shows a statistically significant difference in mean sales between Promotion 1 and Promotion 2.")