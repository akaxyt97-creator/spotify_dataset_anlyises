import numpy as np
import pandas as pd
import streamlit as st 
import matplotlib as plt
import seaborn as sns 


st.title("SPOTIFY  SONG DATA ANALYSIS🎶")
df = pd.read_csv(r"c:\python\DATA ANALYTICS\akash_proj\data\data_by_artist.csv")
df

# Bar chart for top 10 artists by number of songs
top_artists = df['artists'].value_counts().head(10)
st.subheader("Top 10 Artists by Number of Songs")
st.bar_chart(top_artists)
st.write(top_artists)

# Histogram of song popularity
st.subheader("Distribution of Song Popularity")
st.hist_chart = plt.pyplot.figure(figsize=(10, 6))
sns.histplot(df['popularity'], bins=30, kde=True)
st.pyplot(st.hist_chart)

# Line chart of popularity over artists
st.subheader("Average Popularity by Artist")
avg_popularity = df.groupby('artists')['popularity'].mean().sort_values(ascending=False).head(10)
st.line_chart(avg_popularity)

# Pie chart of speechiness
st.subheader("Speechiness Distribution")
speechiness_counts = pd.cut(df['speechiness'], bins=[0, 0.33, 0.66, 1], labels=['Low', 'Medium', 'High']).value_counts()
st.pyplot(plt.pyplot.figure(figsize=(8, 8)))
plt.pyplot.pie(speechiness_counts, labels=speechiness_counts.index, autopct='%1.1f%%', startangle=140)
plt.pyplot.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle
st.pyplot(plt.pyplot.gcf())

# Box Plot of song popularity by artist
st.subheader("Box Plot of Song Popularity by Artist")
plt_box = plt.pyplot.figure(figsize=(12, 6))
sns.boxplot(x='artists', y='popularity', data=df[df['artists'].isin(top_artists.index)], order=top_artists.index)
plt_box.autofmt_xdate(rotation=45)
st.pyplot(plt_box)

# scatter plot of song count
st.subheader("Scatter Plot of Song Count by Artist")
plt_scatter = plt.pyplot.figure(figsize=(10, 6))
sns.scatterplot(x=top_artists.index, y=top_artists.values, s=100)
plt_scatter.autofmt_xdate(rotation=45)
st.pyplot(plt_scatter)























