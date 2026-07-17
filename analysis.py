import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os


# ============================================================
# FIFA WORLD CUP PLAYER PERFORMANCE ANALYSIS
# COMPLETE DATA ANALYSIS AND VISUALIZATION PROJECT
# ============================================================


# ============================================================
# 1. PROJECT SETUP
# ============================================================

sns.set_theme(style="whitegrid")

os.makedirs("visualizations", exist_ok=True)


# ============================================================
# 2. LOAD DATASET
# ============================================================

df = pd.read_csv(
    "data/fifa_world_cup_2026_player_performance.csv"
)


# ============================================================
# 3. BASIC DATA CLEANING
# ============================================================

df = df.drop_duplicates()

print("=" * 70)
print("FIFA WORLD CUP PLAYER PERFORMANCE ANALYSIS")
print("=" * 70)

print(f"\nRows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")


# ============================================================
# 4. BASIC INFORMATION
# ============================================================

print("\nDATA TYPES")
print("-" * 70)

print(df.dtypes)


print("\nMISSING VALUES")
print("-" * 70)

print(df.isnull().sum().sort_values(ascending=False).head(20))


# ============================================================
# 5. NUMERIC COLUMNS
# ============================================================

numeric_columns = df.select_dtypes(
    include=np.number
).columns

print("\nNUMERIC COLUMNS")
print("-" * 70)

print(list(numeric_columns))


# ============================================================
# 6. CATEGORICAL COLUMNS
# ============================================================

categorical_columns = df.select_dtypes(
    include="object"
).columns

print("\nCATEGORICAL COLUMNS")
print("-" * 70)

print(list(categorical_columns))


# ============================================================
# 7. HISTOGRAM - PLAYER AGE
# ============================================================

plt.figure(figsize=(10, 6))

sns.histplot(
    data=df,
    x="age",
    bins=20,
    kde=True
)

plt.title("Distribution of Player Ages")

plt.xlabel("Age")

plt.ylabel("Number of Players")

plt.tight_layout()

plt.savefig(
    "visualizations/01_player_age_histogram.png"
)

plt.show()


# ============================================================
# 8. HISTOGRAM - PLAYER RATINGS
# ============================================================

plt.figure(figsize=(10, 6))

sns.histplot(
    data=df,
    x="player_rating",
    bins=20,
    kde=True
)

plt.title("Distribution of Player Ratings")

plt.xlabel("Player Rating")

plt.ylabel("Number of Players")

plt.tight_layout()

plt.savefig(
    "visualizations/02_player_rating_histogram.png"
)

plt.show()


# ============================================================
# 9. BAR CHART - PLAYERS BY POSITION
# ============================================================

position_counts = df["position"].value_counts()

plt.figure(figsize=(10, 6))

sns.barplot(
    x=position_counts.index,
    y=position_counts.values
)

plt.title("Number of Players by Position")

plt.xlabel("Position")

plt.ylabel("Number of Players")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    "visualizations/03_players_by_position_bar.png"
)

plt.show()


# ============================================================
# 10. PIE CHART - PLAYER POSITIONS
# ============================================================

plt.figure(figsize=(8, 8))

plt.pie(
    position_counts.values,
    labels=position_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Distribution of Players by Position")

plt.tight_layout()

plt.savefig(
    "visualizations/04_player_positions_pie.png"
)

plt.show()


# ============================================================
# 11. BAR CHART - PLAYERS BY TEAM
# ============================================================

team_counts = (
    df["team"]
    .value_counts()
    .head(15)
)

plt.figure(figsize=(12, 7))

sns.barplot(
    x=team_counts.values,
    y=team_counts.index
)

plt.title("Top 15 Teams by Number of Player Records")

plt.xlabel("Number of Players")

plt.ylabel("Team")

plt.tight_layout()

plt.savefig(
    "visualizations/05_top_teams_bar.png"
)

plt.show()


# ============================================================
# 12. PIE CHART - PREFERRED FOOT
# ============================================================

foot_counts = df["preferred_foot"].value_counts()

plt.figure(figsize=(8, 8))

plt.pie(
    foot_counts.values,
    labels=foot_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Preferred Foot Distribution")

plt.tight_layout()

plt.savefig(
    "visualizations/06_preferred_foot_pie.png"
)

plt.show()


# ============================================================
# 13. AVERAGE RATING BY POSITION
# ============================================================

rating_by_position = (
    df.groupby("position")["player_rating"]
    .mean()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=rating_by_position.index,
    y=rating_by_position.values
)

plt.title("Average Player Rating by Position")

plt.xlabel("Position")

plt.ylabel("Average Rating")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    "visualizations/07_average_rating_by_position.png"
)

plt.show()


# ============================================================
# 14. TOP 10 PLAYERS BY RATING
# ============================================================

top_players = (
    df.sort_values(
        "player_rating",
        ascending=False
    )
    .head(10)
)

plt.figure(figsize=(12, 7))

sns.barplot(
    data=top_players,
    x="player_rating",
    y="player_name"
)

plt.title("Top 10 Players by Rating")

plt.xlabel("Player Rating")

plt.ylabel("Player")

plt.tight_layout()

plt.savefig(
    "visualizations/08_top_players_rating.png"
)

plt.show()


# ============================================================
# 15. TOP GOAL SCORERS
# ============================================================

top_scorers = (
    df.sort_values(
        "goals",
        ascending=False
    )
    .head(10)
)

plt.figure(figsize=(12, 7))

sns.barplot(
    data=top_scorers,
    x="goals",
    y="player_name"
)

plt.title("Top 10 Goal Scorers")

plt.xlabel("Goals")

plt.ylabel("Player")

plt.tight_layout()

plt.savefig(
    "visualizations/09_top_goal_scorers.png"
)

plt.show()


# ============================================================
# 16. GOALS BY POSITION
# ============================================================

goals_by_position = (
    df.groupby("position")["goals"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=goals_by_position.index,
    y=goals_by_position.values
)

plt.title("Total Goals by Position")

plt.xlabel("Position")

plt.ylabel("Total Goals")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    "visualizations/10_goals_by_position.png"
)

plt.show()


# ============================================================
# 17. SCATTER PLOT - AGE VS RATING
# ============================================================

plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=df,
    x="age",
    y="player_rating",
    hue="position",
    alpha=0.6
)

plt.title("Age vs Player Rating")

plt.xlabel("Age")

plt.ylabel("Player Rating")

plt.tight_layout()

plt.savefig(
    "visualizations/11_age_vs_rating_scatter.png"
)

plt.show()


# ============================================================
# 18. SCATTER PLOT - GOALS VS RATING
# ============================================================

plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=df,
    x="goals",
    y="player_rating",
    hue="position",
    alpha=0.6
)

plt.title("Goals vs Player Rating")

plt.xlabel("Goals")

plt.ylabel("Player Rating")

plt.tight_layout()

plt.savefig(
    "visualizations/12_goals_vs_rating_scatter.png"
)

plt.show()


# ============================================================
# 19. BOX PLOT - RATING BY POSITION
# ============================================================

plt.figure(figsize=(10, 6))

sns.boxplot(
    data=df,
    x="position",
    y="player_rating"
)

plt.title("Player Rating Distribution by Position")

plt.xlabel("Position")

plt.ylabel("Player Rating")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    "visualizations/13_rating_boxplot.png"
)

plt.show()


# ============================================================
# 20. VIOLIN PLOT - RATING BY POSITION
# ============================================================

plt.figure(figsize=(10, 6))

sns.violinplot(
    data=df,
    x="position",
    y="player_rating"
)

plt.title("Player Rating Distribution by Position")

plt.xlabel("Position")

plt.ylabel("Player Rating")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    "visualizations/14_rating_violinplot.png"
)

plt.show()


# ============================================================
# 21. PASS ACCURACY BY POSITION
# ============================================================

pass_accuracy = (
    df.groupby("position")["pass_accuracy"]
    .mean()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=pass_accuracy.index,
    y=pass_accuracy.values
)

plt.title("Average Pass Accuracy by Position")

plt.xlabel("Position")

plt.ylabel("Pass Accuracy (%)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    "visualizations/15_pass_accuracy_by_position.png"
)

plt.show()


# ============================================================
# 22. EXPECTED GOALS VS ACTUAL GOALS
# ============================================================

plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=df,
    x="expected_goals",
    y="goals",
    alpha=0.6
)

plt.title("Expected Goals vs Actual Goals")

plt.xlabel("Expected Goals")

plt.ylabel("Actual Goals")

plt.tight_layout()

plt.savefig(
    "visualizations/16_expected_goals_vs_actual.png"
)

plt.show()


# ============================================================
# 23. CORRELATION HEATMAP
# ============================================================

correlation_matrix = (
    df[numeric_columns]
    .corr()
)

plt.figure(figsize=(18, 14))

sns.heatmap(
    correlation_matrix,
    cmap="coolwarm",
    linewidths=0.5
)

plt.title("Correlation Heatmap of Player Performance Metrics")

plt.tight_layout()

plt.savefig(
    "visualizations/17_correlation_heatmap.png"
)

plt.show()


# ============================================================
# 24. PAIRPLOT
# ============================================================

selected_columns = [
    "age",
    "goals",
    "assists",
    "player_rating"
]

pairplot = sns.pairplot(
    df[selected_columns].dropna()
)

pairplot.fig.suptitle(
    "Relationships Between Key Player Metrics",
    y=1.02
)

pairplot.savefig(
    "visualizations/18_pairplot.png"
)

plt.show()


# ============================================================
# 25. SUMMARY
# ============================================================

print("\n" + "=" * 70)

print("ANALYSIS COMPLETED SUCCESSFULLY")

print("=" * 70)

print("\nCharts saved in:")

print("visualizations/")