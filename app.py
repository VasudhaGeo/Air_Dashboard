import streamlit as st
import requests
import pandas as pd

API_KEY = "ae157714012b400aeb5fd304072e41ec4097b564"

st.title("🌍 Air Quality Dashboard")

city = st.text_input("Enter City", "Delhi")

url = f"https://api.waqi.info/feed/{city}/?token={API_KEY}"
response = requests.get(url).json()

if response["status"] == "ok":
    data = response["data"]
    
    st.subheader(f"Air Quality in {city}")
    
    st.metric("AQI", data["aqi"])
    
    iaqi = data["iaqi"]
    
    pollutants = {}
    for key in iaqi:
        pollutants[key] = iaqi[key]["v"]
    
    df = pd.DataFrame(list(pollutants.items()), columns=["Pollutant", "Value"])
    
    st.bar_chart(df.set_index("Pollutant"))
else:
    st.error("City not found or API issue")