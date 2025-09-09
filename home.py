import streamlit as st
import pandas as pd
import plotly.express as px

# --- Page Config ---
st.set_page_config(page_title="Spotify Multi-Dashboard", page_icon="🎶", layout="wide")

# --- Load Data ---
@st.cache_data
def load_data():
    return pd.read_csv("dataset.csv")

df = load_data()

# --- Sidebar Navigation ---
st.sidebar.image("https://i.pinimg.com/736x/31/4c/22/314c22bbaf15c9b99b6f0bc42ae88d25.jpg", use_column_width=True)
page = st.sidebar.radio("Navigation", ["🏠 Home", "📊 Analysis"])

# ================= HOME PAGE =================
if page == "🏠 Home":
    st.markdown("<h1 style='text-align: center; color: #1DB954;'>🎧 Welcome to the Spotify Data Portal</h1>", unsafe_allow_html=True)
    st.markdown("##### Analyze, Explore and Compare Spotify Tracks Data from Different Sources!")

    st.markdown("""
        #### 📌 About This Project:
        - This multi-page Streamlit dashboard explores Spotify track-level data from two sources:
            - 🟢 Kaggle (official dataset)
            - 🔵 Web-Scraped Spotify Data
        - It provides rich visualizations, filters, and interactive analytics.

        #### 🚀 What You Can Do:
        - Navigate to **Kaggle or Scraped Dashboards** for independent analysis.
        - Visit the **Comparison Dashboard** to explore trends and differences across datasets.
        - View raw data, top artists, popularity patterns, album releases and more.

        #### 🔧 Tech Stack:
        - Python | Pandas | Streamlit | Plotly  | Matplotlib

        #### 👨‍💻 Developer:
        - *Built with ❤️ by Pooja Punj and Radhika Sharma*
    """)

# ================= ANALYSIS PAGE =================
elif page == "📊 Analysis":
    st.title("📊 Spotify Data Analysis (Interactive)")

    # --- Chart 1: Average Popularity per Genre ---
    avg_popularity = df.groupby('track_genre')['popularity'].mean().sort_values(ascending=False)[:10].reset_index()
    fig1 = px.bar(avg_popularity, x='popularity', y='track_genre', orientation='h',
                  color='popularity', color_continuous_scale='Viridis',
                  title="Top 10 Genres by Average Popularity")
    st.plotly_chart(fig1, use_container_width=True)

    # --- Chart 2: Top 10 Most Popular Tracks ---
    top_tracks = df.sort_values(by='popularity', ascending=False).head(10)
    fig2 = px.bar(top_tracks, x='popularity', y='track_name', orientation='h',
                  color='popularity', color_continuous_scale='Magma',
                  title="Top 10 Most Popular Tracks")
    st.plotly_chart(fig2, use_container_width=True)

    # --- Chart 3: Danceability Distribution ---
    fig3 = px.histogram(df, x='danceability', nbins=30, title="Distribution of Danceability", marginal="box")
    st.plotly_chart(fig3, use_container_width=True)

    # --- Chart 4: Correlation Heatmap ---
    features = ['danceability', 'energy', 'loudness', 'speechiness', 'acousticness',
                'instrumentalness', 'liveness', 'valence', 'tempo']
    corr = df[features].corr().round(2)
    fig4 = px.imshow(corr, text_auto=True, color_continuous_scale="RdBu_r", title="Correlation Between Audio Features")
    st.plotly_chart(fig4, use_container_width=True)

    # --- Chart 5: Energy vs Danceability ---
    sample_df = df.sample(min(2000, len(df)), random_state=42)
    fig5 = px.scatter(sample_df, x='danceability', y='energy', color='track_genre',
                      title="Energy vs Danceability by Genre (Sample)", opacity=0.7)
    st.plotly_chart(fig5, use_container_width=True)

    # --- Chart 6: Tempo vs Valence ---
    fig6 = px.scatter(sample_df, x='tempo', y='valence', color='track_genre',
                      title="Tempo vs Valence (Mood vs Speed)", opacity=0.7)
    st.plotly_chart(fig6, use_container_width=True)

    # --- Chart 7: Explicit vs Non-Explicit ---
    top_genres = df['track_genre'].value_counts().head(10).index
    explicit_counts = df[df['track_genre'].isin(top_genres)].groupby(['track_genre', 'explicit']).size().reset_index(name='count')
    fig7 = px.bar(explicit_counts, x='track_genre', y='count', color='explicit',
                  barmode='group', title="Explicit vs Non-Explicit Songs (Top 10 Genres)")
    fig7.update_xaxes(tickangle=45)
    st.plotly_chart(fig7, use_container_width=True)
