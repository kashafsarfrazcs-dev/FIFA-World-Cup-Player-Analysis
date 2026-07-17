import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="FIFA World Cup Player Analysis",
    page_icon="⚽",
    layout="wide"
)


# ============================================================
# LOAD DATASET
# ============================================================

@st.cache_data
def load_data():

    df = pd.read_csv(
        "data/fifa_world_cup_2026_player_performance.csv"
    )

    return df


df = load_data()
search_name = st.text_input("Search for a player")

if search_name:
    result = df[
        df["player_name"].str.contains(
            search_name,
            case=False,
            na=False
        )
    ]

    st.dataframe(result, width="stretch")


# ============================================================
# PAGE TITLE
# ============================================================

st.title(" FIFA World Cup Player Performance Dashboard")

st.write(
    "An interactive data analysis and visualization dashboard "
    "for exploring FIFA World Cup player performance."
)


# ============================================================
# SIDEBAR FILTERS
# ============================================================

st.sidebar.header("🔍 Dashboard Filters")


# Position filter

positions = sorted(
    df["position"].dropna().unique()
)

selected_position = st.sidebar.selectbox(
    "Select Position",
    ["All Positions"] + positions
)


# Team filter

teams = sorted(
    df["team"].dropna().unique()
)

selected_team = st.sidebar.selectbox(
    "Select Team",
    ["All Teams"] + teams
)


# Age filter

min_age = int(df["age"].min())
max_age = int(df["age"].max())

selected_age = st.sidebar.slider(
    "Select Age Range",
    min_value=min_age,
    max_value=max_age,
    value=(min_age, max_age)
)


# Rating filter

min_rating = float(
    df["player_rating"].min()
)

max_rating = float(
    df["player_rating"].max()
)

selected_rating = st.sidebar.slider(
    "Select Rating Range",
    min_value=min_rating,
    max_value=max_rating,
    value=(min_rating, max_rating)
)


# ============================================================
# APPLY FILTERS
# ============================================================

filtered_df = df.copy()


if selected_position != "All Positions":

    filtered_df = filtered_df[
        filtered_df["position"]
        == selected_position
    ]


if selected_team != "All Teams":

    filtered_df = filtered_df[
        filtered_df["team"]
        == selected_team
    ]


filtered_df = filtered_df[
    (filtered_df["age"] >= selected_age[0])
    &
    (filtered_df["age"] <= selected_age[1])
]


filtered_df = filtered_df[
    (filtered_df["player_rating"] >= selected_rating[0])
    &
    (filtered_df["player_rating"] <= selected_rating[1])
]


# ============================================================
# KPI METRICS
# ============================================================

st.header(" Dashboard Overview")


col1, col2, col3, col4 = st.columns(4)


with col1:

    st.metric(
        "Total Players",
        f"{len(filtered_df):,}"
    )


with col2:

    st.metric(
        "Teams",
        filtered_df["team"].nunique()
    )


with col3:

    st.metric(
        "Average Rating",
        round(
            filtered_df["player_rating"].mean(),
            2
        )
    )


with col4:

    st.metric(
        "Total Goals",
        int(
            filtered_df["goals"].sum()
        )
    )


# ============================================================
# FIRST ROW OF VISUALIZATIONS
# ============================================================

st.header(" Player Overview")


col1, col2 = st.columns(2)


# ------------------------------------------------------------
# PLAYER AGE DISTRIBUTION
# ------------------------------------------------------------

with col1:

    st.subheader("Player Age Distribution")

    fig, ax = plt.subplots(
        figsize=(8, 5)
    )

    sns.histplot(
        data=filtered_df,
        x="age",
        bins=20,
        kde=True,
        ax=ax
    )

    ax.set_xlabel("Age")

    ax.set_ylabel("Number of Players")

    st.pyplot(fig)


# ------------------------------------------------------------
# PLAYER RATING DISTRIBUTION
# ------------------------------------------------------------

with col2:

    st.subheader("Player Rating Distribution")

    fig, ax = plt.subplots(
        figsize=(8, 5)
    )

    sns.histplot(
        data=filtered_df,
        x="player_rating",
        bins=20,
        kde=True,
        ax=ax
    )

    ax.set_xlabel("Player Rating")

    ax.set_ylabel("Number of Players")

    st.pyplot(fig)


# ============================================================
# SECOND ROW OF VISUALIZATIONS
# ============================================================

st.header("Position Analysis")


col1, col2 = st.columns(2)


# ------------------------------------------------------------
# PLAYERS BY POSITION
# ------------------------------------------------------------

with col1:

    st.subheader("Players by Position")

    position_counts = (
        filtered_df["position"]
        .value_counts()
    )

    fig, ax = plt.subplots(
        figsize=(8, 5)
    )

    sns.barplot(
        x=position_counts.values,
        y=position_counts.index,
        ax=ax
    )

    ax.set_xlabel("Number of Players")

    ax.set_ylabel("Position")

    st.pyplot(fig)


# ------------------------------------------------------------
# POSITION PIE CHART
# ------------------------------------------------------------

with col2:

    st.subheader("Position Distribution")

    position_counts = (
        filtered_df["position"]
        .value_counts()
    )

    fig, ax = plt.subplots(
        figsize=(8, 5)
    )

    ax.pie(
        position_counts.values,
        labels=position_counts.index,
        autopct="%1.1f%%",
        startangle=90
    )

    ax.set_title(
        "Player Distribution by Position"
    )

    st.pyplot(fig)


# ============================================================
# TOP PLAYERS
# ============================================================

st.header("🏆 Top Players")


top_players = (
    filtered_df
    .sort_values(
        by="player_rating",
        ascending=False
    )
    [
        [
            "player_name",
            "team",
            "position",
            "player_rating",
            "goals",
            "assists"
        ]
    ]
    .head(10)
)


st.dataframe(
    top_players,
    use_container_width=True
)


# ============================================================
# TOP PLAYERS CHART
# ============================================================

fig, ax = plt.subplots(
    figsize=(12, 6)
)


sns.barplot(
    data=top_players,
    x="player_rating",
    y="player_name",
    ax=ax
)


ax.set_title(
    "Top 10 Players by Rating"
)


ax.set_xlabel(
    "Player Rating"
)


ax.set_ylabel(
    "Player"
)


st.pyplot(fig)


# ============================================================
# FILTERED DATA TABLE
# ============================================================

st.header("📋 Filtered Player Data")


st.dataframe(
    filtered_df,
    use_container_width=True
)