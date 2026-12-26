import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Marketing Campaign Dashboard",
    page_icon="📊",
    layout="wide"
)

# =========================================================
# LOAD DATA
# =========================================================

df = pd.read_csv("WA_Marketing-Campaign.csv")

# =========================================================
# TITLE
# =========================================================

st.title("📊 Marketing Campaign Analysis Dashboard")

st.write(
    "Analysis of sales performance across promotions, "
    "market sizes and campaign weeks."
)

# =========================================================
# SIDEBAR FILTERS
# =========================================================

st.sidebar.header("Filters")

# Promotion filter
promotion_options = sorted(df["Promotion"].unique())

selected_promotions = st.sidebar.multiselect(
    "Select Promotion",
    promotion_options,
    default=promotion_options
)

# Market size filter
market_options = sorted(df["MarketSize"].unique())

selected_markets = st.sidebar.multiselect(
    "Select Market Size",
    market_options,
    default=market_options
)

# Week filter
week_options = sorted(df["week"].unique())

selected_weeks = st.sidebar.multiselect(
    "Select Week",
    week_options,
    default=week_options
)

# =========================================================
# FILTER DATA
# =========================================================

filtered_df = df[
    (df["Promotion"].isin(selected_promotions)) &
    (df["MarketSize"].isin(selected_markets)) &
    (df["week"].isin(selected_weeks))
]

# =========================================================
# KPI CARDS
# =========================================================

total_records = len(filtered_df)

average_sales = filtered_df["SalesInThousands"].mean()

if len(filtered_df) > 0:

    best_promotion = (
        filtered_df.groupby("Promotion")["SalesInThousands"]
        .mean()
        .idxmax()
    )

    best_market = (
        filtered_df.groupby("MarketSize")["SalesInThousands"]
        .mean()
        .idxmax()
    )

else:

    best_promotion = "N/A"
    best_market = "N/A"


col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Records",
    total_records
)

col2.metric(
    "Average Sales",
    f"{average_sales:.2f}K" if total_records > 0 else "N/A"
)

col3.metric(
    "Best Promotion",
    f"Promotion {best_promotion}"
)

col4.metric(
    "Best Market Size",
    best_market
)

# =========================================================
# CHECK FOR EMPTY FILTER RESULT
# =========================================================

if filtered_df.empty:

    st.warning(
        "No data available for the selected filters. "
        "Please select at least one value from each filter."
    )

    st.stop()

# =========================================================
# PREPARE DATA
# =========================================================

promotion_sales = (
    filtered_df.groupby("Promotion")["SalesInThousands"]
    .mean()
)

market_sales = (
    filtered_df.groupby("MarketSize")["SalesInThousands"]
    .mean()
)

weekly_sales = (
    filtered_df.groupby("week")["SalesInThousands"]
    .mean()
)

market_counts = filtered_df["MarketSize"].value_counts()

# =========================================================
# ROW 1 — PROMOTION & MARKET SIZE
# =========================================================

col1, col2 = st.columns(2)

# ---------------------------------------------------------
# Average Sales by Promotion
# ---------------------------------------------------------

with col1:

    st.subheader("Average Sales by Promotion")

    fig, ax = plt.subplots(figsize=(7, 4))

    promotion_sales.plot(
        kind="bar",
        ax=ax,
        color=["#4C78A8", "#F58518", "#54A24B"]
    )

    ax.set_xlabel("Promotion")
    ax.set_ylabel("Average Sales (in Thousands)")
    ax.grid(axis="y", linestyle="--", alpha=0.3)

    for container in ax.containers:
        ax.bar_label(container, fmt="%.2f")

    plt.xticks(rotation=0)
    plt.tight_layout()

    st.pyplot(fig)

# ---------------------------------------------------------
# Average Sales by Market Size
# ---------------------------------------------------------

with col2:

    st.subheader("Average Sales by Market Size")

    fig, ax = plt.subplots(figsize=(7, 4))

    market_sales.plot(
        kind="bar",
        ax=ax,
        color=["#4C78A8", "#F58518", "#54A24B"]
    )

    ax.set_xlabel("Market Size")
    ax.set_ylabel("Average Sales (in Thousands)")
    ax.grid(axis="y", linestyle="--", alpha=0.3)

    for container in ax.containers:
        ax.bar_label(container, fmt="%.2f")

    plt.xticks(rotation=0)
    plt.tight_layout()

    st.pyplot(fig)

# =========================================================
# ROW 2 — WEEKLY SALES & MARKET DISTRIBUTION
# =========================================================

col1, col2 = st.columns(2)

# ---------------------------------------------------------
# Average Sales by Week
# ---------------------------------------------------------

with col1:

    st.subheader("Average Sales by Week")

    fig, ax = plt.subplots(figsize=(7, 4))

    ax.plot(
        weekly_sales.index,
        weekly_sales.values,
        marker="o",
        linewidth=2
    )

    for x, y in zip(
        weekly_sales.index,
        weekly_sales.values
    ):

        ax.text(
            x,
            y + 0.05,
            f"{y:.2f}",
            ha="center"
        )

    ax.set_xlabel("Week")
    ax.set_ylabel("Average Sales (in Thousands)")
    ax.grid(True, linestyle="--", alpha=0.3)

    plt.tight_layout()

    st.pyplot(fig)

# ---------------------------------------------------------
# Market Size Distribution
# ---------------------------------------------------------

with col2:

    st.subheader("Market Size Distribution")

    fig, ax = plt.subplots(figsize=(6, 4))

    ax.pie(
        market_counts,
        labels=market_counts.index,
        autopct="%1.1f%%",
        startangle=90
    )

    ax.axis("equal")

    plt.tight_layout()

    st.pyplot(fig)

# =========================================================
# ROW 3 — BOX PLOT
# =========================================================

st.subheader("Sales Distribution: Promotion 1 vs Promotion 2")

box_df = filtered_df[
    filtered_df["Promotion"].isin([1, 2])
]

if not box_df.empty:

    fig, ax = plt.subplots(figsize=(10, 4.5))

    sns.boxplot(
        data=box_df,
        x="Promotion",
        y="SalesInThousands",
        palette=["#4C78A8", "#F58518"],
        width=0.45,
        ax=ax
    )

    ax.set_xlabel("Promotion")
    ax.set_ylabel("Sales (in Thousands)")

    ax.set_xticklabels(
        ["Promotion 1", "Promotion 2"]
    )

    ax.grid(
        axis="y",
        linestyle="--",
        alpha=0.3
    )

    plt.tight_layout()

    st.pyplot(fig)

else:

    st.info(
        "Select Promotion 1 and/or Promotion 2 "
        "to display the box plot."
    )

# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.caption(
    "Marketing Campaign Statistical Analysis | "
    "Sales measured in thousands"
)