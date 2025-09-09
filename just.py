# spotify_analysis_app.py
import pandas as pd
import plotly.express as px
import streamlit as st

# ===== Streamlit Page Setup =====
st.set_page_config(page_title="Spotify Data Analysis", layout="wide")
st.title("🎵 Spotify Data Analysis Dashboard")

# ===== Load Data =====
df = pd.read_csv("dataset.csv")

# ===== Chart 1: Average Popularity per Genre =====
st.subheader("1️⃣ Top 10 Genres by Average Popularity")
avg_popularity = df.groupby('track_genre')['popularity'].mean().sort_values(ascending=False)[:10]
fig1 = px.bar(
    avg_popularity,
    x=avg_popularity.values,
    y=avg_popularity.index,
    orientation='h',
    color=avg_popularity.values,
    color_continuous_scale='Viridis',
    labels={'x': 'Average Popularity', 'y': 'Genre'},
    title="Top 10 Genres by Average Popularity"
)
st.plotly_chart(fig1, use_container_width=True)

# ===== Chart 2: Top 10 Most Popular Tracks =====
st.subheader("2️⃣ Top 10 Most Popular Tracks")
top_tracks = df.sort_values(by='popularity', ascending=False).head(10)
fig2 = px.bar(
    top_tracks,
    x='popularity',
    y='track_name',
    orientation='h',
    color='popularity',
    color_continuous_scale='Magma',
    title="Top 10 Most Popular Tracks"
)
st.plotly_chart(fig2, use_container_width=True)

# ===== Chart 3: Danceability Distribution =====
st.subheader("3️⃣ Distribution of Danceability")
fig3 = px.histogram(
    df,
    x='danceability',
    nbins=30,
    marginal="box",
    color_discrete_sequence=['blue'],
    title="Distribution of Danceability"
)
st.plotly_chart(fig3, use_container_width=True)

# ===== Chart 4: Correlation Heatmap =====
st.subheader("4️⃣ Correlation Between Audio Features")
features = ['danceability', 'energy', 'loudness', 'speechiness', 'acousticness',
            'instrumentalness', 'liveness', 'valence', 'tempo']
corr = df[features].corr().round(2)
fig4 = px.imshow(
    corr,
    text_auto=True,
    color_continuous_scale="RdBu_r",
    title="Correlation Between Audio Features"
)
st.plotly_chart(fig4, use_container_width=True)

# ===== Chart 5: Energy vs Danceability =====
st.subheader("5️⃣ Energy vs Danceability by Genre")
sample_df = df.sample(min(2000, len(df)), random_state=42)
fig5 = px.scatter(
    sample_df,
    x='danceability',
    y='energy',
    color='track_genre',
    hover_data=['track_name', 'artists'],
    title="Energy vs Danceability by Genre (Sample)",
    opacity=0.7
)
st.plotly_chart(fig5, use_container_width=True)

# ===== Chart 6: Tempo vs Valence =====
st.subheader("6️⃣ Tempo vs Valence (Mood vs Speed)")
fig6 = px.scatter(
    sample_df,
    x='tempo',
    y='valence',
    color='track_genre',
    hover_data=['track_name', 'artists'],
    title="Tempo vs Valence (Mood vs Speed)",
    opacity=0.7
)
st.plotly_chart(fig6, use_container_width=True)

# ===== Chart 7: Explicit vs Non-Explicit =====
st.subheader("7️⃣ Explicit vs Non-Explicit Songs (Top 10 Genres)")
top_genres = df['track_genre'].value_counts().head(10).index
explicit_counts = df[df['track_genre'].isin(top_genres)].groupby(['track_genre', 'explicit']).size().reset_index(name='count')
fig7 = px.bar(
    explicit_counts,
    x='track_genre',
    y='count',
    color='explicit',
    barmode='group',
    title="Explicit vs Non-Explicit Songs (Top 10 Genres)"
)
st.plotly_chart(fig7, use_container_width=True)

st.success("✅ Analysis Complete - All charts displayed interactively!")
