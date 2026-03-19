import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Smart Sales Analytics", layout="wide")

df = pd.read_csv("https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv")

st.markdown("""
<style>
.main {
    background-color: #0E1117;
    color: white;
}
.card {
    background-color: #1E222A;
    padding: 20px;
    border-radius: 10px;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

st.title("🚀 Smart Sales Analytics Platform")

total_sales = df["total_bill"].sum()
avg_tip = df["tip"].mean()
top_day = df.groupby("day")["total_bill"].sum().idxmax()

col1, col2, col3 = st.columns(3)

col1.markdown(f"<div class='card'><h3>💰 Total Revenue</h3><h2>{total_sales:.2f}</h2></div>", unsafe_allow_html=True)
col2.markdown(f"<div class='card'><h3>💵 Avg Tip</h3><h2>{avg_tip:.2f}</h2></div>", unsafe_allow_html=True)
col3.markdown(f"<div class='card'><h3>🔥 Best Day</h3><h2>{top_day}</h2></div>", unsafe_allow_html=True)

st.sidebar.header("🔍 Filters")

day = st.sidebar.multiselect("Select Day", df["day"].unique(), default=df["day"].unique())
time = st.sidebar.multiselect("Select Time", df["time"].unique(), default=df["time"].unique())
sex = st.sidebar.multiselect("Select Gender", df["sex"].unique(), default=df["sex"].unique())

filtered_df = df[
    (df["day"].isin(day)) &
    (df["time"].isin(time)) &
    (df["sex"].isin(sex))
]

st.subheader("📊 Sales by Day")

day_data = filtered_df.groupby("day")["total_bill"].sum().reset_index()

fig = px.bar(
    day_data,
    x="day",
    y="total_bill",
    color="day",
    template="plotly_dark"
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("📊 Sales by Time")

time_data = filtered_df.groupby("time")["total_bill"].sum().reset_index()

fig2 = px.bar(
    time_data,
    x="time",
    y="total_bill",
    color="time",
    template="plotly_dark"
)

st.plotly_chart(fig2, use_container_width=True)

st.subheader("🧠 Business Insights")

top_time = df.groupby("time")["total_bill"].sum().idxmax()
top_gender = df.groupby("sex")["total_bill"].sum().idxmax()

st.write(f"🔥 Eng foydali kun: {top_day}")
st.write(f"⏰ Eng daromadli vaqt: {top_time}")
st.write(f"👤 Eng ko‘p sarflaydigan: {top_gender}")

st.success("👉 Tavsiya: Kechki payt va asosiy mijozlarga e’tibor qaratish kerak.")

st.subheader("📋 Data Preview")
st.dataframe(filtered_df)