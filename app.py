"""Streamlit interface for synthetic fixture data."""
import pandas as pd
import streamlit as st

from core import SAMPLES, process_records

st.set_page_config(page_title="Email Checker - Portfolio Demo", page_icon="📊")
st.title("Email Checker — Portfolio Demo")
st.info("This offline demonstration uses fictional records only. It does not contact websites or check real accounts.")
selected = st.multiselect("Select fictional sample records", list(SAMPLES), default=list(SAMPLES))
if st.button("Process samples"):
    rows = process_records(selected)
    df = pd.DataFrame(rows, columns=["Record", "Source", "Status"])
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.write(f"{len(df)} structured result rows")
    st.download_button("Download sample results", df.to_csv(index=False), file_name="sample_results.csv", mime="text/csv")
