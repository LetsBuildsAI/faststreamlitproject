"""Sample Streamlit app — pair with the FastAPI server for the API status tile."""

import streamlit as st

from streamlit_app.health_client import fetch_health

API_BASE_DEFAULT = "http://127.0.0.1:8000"

st.set_page_config(page_title="faststreamlitproject", layout="centered")
st.title("faststreamlitproject")
st.caption("Standalone Streamlit package under ``src/streamlit_app/``; API in ``faststreamlitproject``.")

api_base = st.text_input("API base URL", value=API_BASE_DEFAULT)

if st.button("Check API /health"):
    data = fetch_health(api_base)
    if data is not None:
        st.success(f"API reachable: {data!r}")
    else:
        st.warning(
            "Could not reach /health. Start the API: "
            "`python -m faststreamlitproject` or `uvicorn faststreamlitproject.api.main:app`."
        )

name = st.text_input("Your name", placeholder="Ada")
if st.button("Say hello"):
    st.write(f"Hello, {name or 'stranger'}!")
