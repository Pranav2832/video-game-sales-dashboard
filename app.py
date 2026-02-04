import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


st.set_page_config(
    page_title="Video Game Sales Dashboard",
    page_icon="🎮",
    layout="wide"
)

st.title("🎮 Global Video Game Sales Analysis")
st.markdown(
    """
    This interactive dashboard explores **global video game sales trends**
    across **time, genres, platforms, and review scores**.
    Use the filters on the left to customize the analysis.
    """
)

df = pd.read_csv("Video_Games.csv")

df['Year_of_Release'] = pd.to_numeric(df['Year_of_Release'], errors='coerce')
df['User_Score'] = pd.to_numeric(df['User_Score'], errors='coerce')

df = df.dropna(subset=['Year_of_Release', 'Global_Sales', 'Genre', 'Platform'])

st.sidebar.header("🎯 Filters")

year_range = st.sidebar.slider(
    "Select Year Range",
    int(df['Year_of_Release'].min()),
    int(df['Year_of_Release'].max()),
    (2000, 2016)
)

genre = st.sidebar.multiselect(
    "Select Genre(s)",
    sorted(df['Genre'].unique()),
    default=sorted(df['Genre'].unique())
)

platform = st.sidebar.multiselect(
    "Select Platform(s)",
    sorted(df['Platform'].unique()),
    default=sorted(df['Platform'].unique())
)

filtered = df[
    (df['Year_of_Release'].between(year_range[0], year_range[1])) &
    (df['Genre'].isin(genre)) &
    (df['Platform'].isin(platform))
]

col1, col2, col3 = st.columns(3)

col1.metric(
    "🎮 Total Games",
    f"{filtered.shape[0]:,}"
)

col2.metric(
    "🌍 Total Global Sales (M)",
    f"{filtered['Global_Sales'].sum():.1f}"
)

col3.metric(
    "⭐ Avg Critic Score",
    f"{filtered['Critic_Score'].mean():.1f}"
)

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.subheader("📈 Sales Over Time")
    sales_year = filtered.groupby('Year_of_Release')['Global_Sales'].sum()

    fig, ax = plt.subplots()
    ax.plot(sales_year.index, sales_year.values)
    ax.set_xlabel("Year")
    ax.set_ylabel("Global Sales (Millions)")
    st.pyplot(fig)

with col2:
    st.subheader("🎭 Sales by Genre")
    genre_sales = filtered.groupby('Genre')['Global_Sales'].sum().sort_values(ascending=False)

    fig, ax = plt.subplots()
    genre_sales.plot(kind='bar', ax=ax)
    ax.set_xlabel("Genre")
    ax.set_ylabel("Global Sales (Millions)")
    st.pyplot(fig)

col1, col2 = st.columns(2)

with col1:
    st.subheader("🕹 Top Platforms by Sales")
    platform_sales = (
        filtered.groupby('Platform')['Global_Sales']
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    fig, ax = plt.subplots()
    platform_sales.plot(kind='bar', ax=ax)
    ax.set_xlabel("Platform")
    ax.set_ylabel("Global Sales (Millions)")
    st.pyplot(fig)

with col2:
    st.subheader("⭐ Critic Score vs Global Sales")
    score_df = filtered.dropna(subset=['Critic_Score'])

    fig, ax = plt.subplots()
    ax.scatter(score_df['Critic_Score'], score_df['Global_Sales'])
    ax.set_xlabel("Critic Score")
    ax.set_ylabel("Global Sales (Millions)")
    st.pyplot(fig)

st.markdown("---")
st.markdown(
    "📊 **Data Source:** Video Game Sales Dataset | "
    "📁 **Created for:** Winter 2025/26 Final Project"
)


