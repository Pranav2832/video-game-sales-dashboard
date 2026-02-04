#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Video Game Sales Dashboard")

df = pd.read_csv("Video_Games.csv")

df['Year_of_Release'] = pd.to_numeric(df['Year_of_Release'], errors='coerce')
df['User_Score'] = pd.to_numeric(df['User_Score'], errors='coerce')
df = df.dropna(subset=['Year_of_Release', 'Global_Sales'])

genre = st.selectbox("Select Genre", sorted(df['Genre'].dropna().unique()))
platform = st.selectbox("Select Platform", sorted(df['Platform'].dropna().unique()))

filtered = df[(df['Genre'] == genre) & (df['Platform'] == platform)]

sales_year = filtered.groupby('Year_of_Release')['Global_Sales'].sum()

fig, ax = plt.subplots()
ax.plot(sales_year.index, sales_year.values)
ax.set_title("Sales Over Time")
ax.set_xlabel("Year")
ax.set_ylabel("Global Sales")

st.pyplot(fig)

