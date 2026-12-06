import streamlit as st
import pandas as pd

df = pd.read_csv("pakistan_aqi.csv")

st.title("Pakistan Air Quality Dashboard by Adeela Tariq")
st.write("Data from 10 cities, 2015 to 2025")

# Step 1: create the filters
st.sidebar.header("Filters")
years = st.sidebar.multiselect(
    "Select year",
    sorted(df["year"].unique()),
    default=list(df["year"].unique())
)
cities = st.sidebar.multiselect(
    "Select cities",
    sorted(df["city"].unique()),
    default=list(df["city"].unique())
)

# Step 2: use the filters
filtered = df[(df["year"].isin(years)) & (df["city"].isin(cities))]

# Step 3: stop if nothing is selected
if filtered.empty:
    st.warning("Please select at least one year and one city.")
    st.stop()
    ###
by_city = filtered.groupby("city")["aqi_annual_avg"].mean().sort_values(ascending=False)

col1, col2, col3 = st.columns(3)
col1.metric("Most polluted city", by_city.index[0], f"AQI {by_city.iloc[0]:.0f}", delta_color="off")
col2.metric("Avg times above WHO limit", f"{filtered['who_ratio_annual'].mean():.1f}x")
col3.metric("Avg unhealthy months/year", f"{filtered['months_unhealthy'].mean():.1f}")

# Step 4: show results
st.dataframe(filtered)

st.subheader("Average AQI by City")
city_avg = filtered.groupby("city")["aqi_annual_avg"].mean().sort_values(ascending=False)
st.bar_chart(city_avg)

st.subheader("AQI Trend Over Time")
trend = filtered.pivot_table(index=filtered["year"].astype(str), columns="city", values="aqi_annual_avg")
st.line_chart(trend)
