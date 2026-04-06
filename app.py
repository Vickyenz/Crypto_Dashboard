import streamlit as st
import pandas as pd

import requests

import plotly.express as px

st.set_page_config(
    page_title="Crypto Dashboard",
    page_icon="📈",
    layout="wide"
)

@st.cache_data(ttl= 60)
def fetch_data():

    url = "https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&order=market_cap_rank&per_page=20"
    return pd.DataFrame(requests.get(url).json())

df = fetch_data()


show_gainers = st.toggle("Show Gainers Only", value=False)
if show_gainers:
    display_df = df[df["price_change_percentage_24h"] > 0]
else:
    display_df = df

st.dataframe(display_df)
st.divider()
highest_gainer = df.loc[df["price_change_percentage_24h"].idxmax()]
lowest_loser = df.loc[df["price_change_percentage_24h"].idxmin()]
col1, col2, = st.columns(2)
col1.metric(label=f"Biggest Gainer: {highest_gainer['name']}", value=f"${highest_gainer['current_price']:,.2f}", delta=f"{highest_gainer['price_change_percentage_24h']:.2f}%")
col2.metric(label=f"Biggest Drop: {lowest_loser['name']}", value=f"${lowest_loser['current_price']:,.2f}", delta=f"{lowest_loser['price_change_percentage_24h']:.2f}%")
st.divider()



if st.button("💾 Save Snapshot"):
    df.to_csv("Crypto_Snapshot.csv", index=False)
    st.success("Saved")
st.divider()
fig = px.bar(df, x="name", y="current_price", title="Current Price of Top 20 Cryptocurrencies")
st.plotly_chart(fig, use_container_width=True)
st.divider()


st.subheader("Cryptocurrencies That Went Up In The Last 24 Hours")
# Filter coins that went up
up_coins = df[df["price_change_percentage_24h"] > 0]

# Create 3-column layout
cols = st.columns(3)



for index, coin in up_coins.iterrows():
    col = cols[index % 3]
    with col:
        st.metric(label=f"{coin['name']}", value=f"${coin['current_price']:,.2f}", delta=f"{coin['price_change_percentage_24h']:.2f}%")
