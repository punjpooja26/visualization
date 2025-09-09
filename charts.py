# spotify_analysis.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ========== LOAD DATA ==========
df = pd.read_csv("dataset.csv")  # Make sure dataset.csv is in the same folder

# ========== SETUP ==========
sns.set(style="whitegrid")

# ========== PLOT 1: Average Popularity per Genre ==========
plt.figure(figsize=(14, 8))
plt.subplot(2, 2, 1)
avg_popularity = df.groupby('track_genre')['popularity'].mean().sort_values(ascending=False)[:10]
sns.barplot(x=avg_popularity.values, y=avg_popularity.index, palette="viridis")
plt.title("Top 10 Genres by Average Popularity")
plt.xlabel("Average Popularity")
plt.ylabel("Genre")

# ========== PLOT 2: Top 10 Most Popular Tracks ==========
plt.subplot(2, 2, 2)
top_tracks = df.sort_values(by='popularity', ascending=False).head(10)
sns.barplot(x='popularity', y='track_name', data=top_tracks, palette="magma")
plt.title("Top 10 Most Popular Tracks")
plt.xlabel("Popularity")
plt.ylabel("Track Name")

# ========== PLOT 3: Danceability Distribution ==========
plt.subplot(2, 2, 3)
sns.histplot(df['danceability'], kde=True, color='blue', bins=30)
plt.title("Distribution of Danceability")
plt.xlabel("Danceability")

# ========== PLOT 4: Correlation Heatmap ==========
plt.subplot(2, 2, 4)
features = ['danceability', 'energy', 'loudness', 'speechiness', 'acousticness',
            'instrumentalness', 'liveness', 'valence', 'tempo']
corr = df[features].corr()
sns.heatmap(corr, annot=False, cmap='coolwarm')
plt.title("Correlation Between Audio Features")

plt.tight_layout()
plt.show()

# ========== PLOT 5: Energy vs Danceability ==========
plt.figure(figsize=(14, 8))
plt.subplot(2, 2, 1)
sample_df = df.sample(2000, random_state=42)  # sample to avoid clutter
sns.scatterplot(x='danceability', y='energy', hue='track_genre', data=sample_df,
                palette="tab10", alpha=0.7, s=60)
plt.title("Energy vs Danceability by Genre (Sample)")
plt.xlabel("Danceability")
plt.ylabel("Energy")
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left', fontsize='small')

# ========== PLOT 6: Tempo vs Valence ==========
plt.subplot(2, 2, 2)
sns.scatterplot(x='tempo', y='valence', data=sample_df, hue='track_genre',
                palette="tab10", alpha=0.7, s=60)
plt.title("Tempo vs Valence (Mood vs Speed)")
plt.xlabel("Tempo (BPM)")
plt.ylabel("Valence (Happiness)")
plt.legend([],[], frameon=False)  # hide legend for clarity

# ========== PLOT 7: Explicit vs Non-Explicit ==========
plt.subplot(2, 1, 2)
top_genres = df['track_genre'].value_counts().head(10).index
explicit_counts = df[df['track_genre'].isin(top_genres)].groupby(['track_genre', 'explicit']).size().reset_index(name='count')
sns.barplot(x='track_genre', y='count', hue='explicit', data=explicit_counts, palette="Set2")
plt.title("Explicit vs Non-Explicit Songs (Top 10 Genres)")
plt.xlabel("Genre")
plt.ylabel("Number of Songs")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()