import streamlit as st
import requests
import folium
from streamlit_folium import st_folium

st.set_page_config(page_title="TrafficSense Pune", page_icon="🚦")

st.title("🚦 TrafficSense Pune")

source = st.text_input("From", "Wakad")
destination = st.text_input("To", "Hinjewadi")

# 🔑 Initialize session state
if "result" not in st.session_state:
    st.session_state.result = None

# 🚀 Button click
if st.button("🚀 Check Traffic"):
    with st.spinner("Fetching traffic... 🚦"):
        try:
            res = requests.get(
                "http://127.0.0.1:8000/route",
                params={"source": source, "destination": destination}
            ).json()

            if res and "distance" in res:
                st.session_state.result = res   # ✅ SAVE DATA
            else:
                st.error("⚠️ Could not fetch route")

        except:
            st.error("🚨 Backend error")

# 🎯 ALWAYS SHOW DATA (persistent)
if st.session_state.result:
    res = st.session_state.result

    st.metric("Distance", res["distance"])
    st.metric("Live Traffic Time", res["traffic"])

    m = folium.Map(location=res["coords"][0], zoom_start=13)
    folium.PolyLine(res["coords"], color="cyan").add_to(m)
    st_folium(m)