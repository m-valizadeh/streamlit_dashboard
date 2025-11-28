import streamlit as st
import pandas as pd
import altair as alt

st.title("Excel Data Dashboard")

uploaded = st.file_uploader("Upload Excel File", type=["xlsx"])

if uploaded:
    df = pd.read_excel(uploaded)
    st.write("Preview:", df.head())

    numeric_cols = df.select_dtypes("number").columns
    if len(numeric_cols) > 0:
        col = st.selectbox("Select numeric column for chart", numeric_cols)

        chart = alt.Chart(df).mark_bar().encode(
            x=alt.X(col, bin=True),
            y='count()'
        )
        st.altair_chart(chart, use_container_width=True)

    st.download_button("Download Processed Excel", df.to_excel(index=False), "processed.xlsx")
