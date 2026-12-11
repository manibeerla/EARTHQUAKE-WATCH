
import streamlit as st
import pandas as pd
from earthquake import create_report

st.set_page_config(
    page_title="Earthquake Watch",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 Earthquake Watch")
st.subheader("Earthquake Monitoring System")

st.write("Enter earthquake information below.")

if "records" not in st.session_state:
    st.session_state.records = []

with st.form("earthquake_form"):

    location = st.text_input("Enter location")

    magnitude = st.number_input(
        "Magnitude",
        min_value=0.0,
        max_value=10.0,
        value=2.0,
        step=0.1
    )

    depth = st.number_input(
        "Depth (km)",
        min_value=0.0,
        value=10.0,
        step=1.0
    )

    submit = st.form_submit_button("Check Earthquake")

if submit:

    if not location.strip():
        st.error("Please enter a location.")

    else:
        report = create_report(location, magnitude, depth)

        st.session_state.records.append(report)

        st.success("Earthquake record added!")

        if report["Status"] == "Major":
            st.error("Major earthquake! Follow official safety guidance.")
        elif report["Status"] == "Strong":
            st.warning("Strong earthquake detected!")
        else:
            st.info("Earthquake record processed.")

if st.session_state.records:

    st.header("Earthquake Reports")

    df = pd.DataFrame(st.session_state.records)

    st.dataframe(df, use_container_width=True)

    st.metric(
        "Total Records",
        len(st.session_state.records)
    )

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Report",
        csv,
        "earthquake_report.csv",
        "text/csv"
    )
