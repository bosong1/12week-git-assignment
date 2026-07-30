import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Title")

with st.container(border=True):

    if st.button("Recruit Searching"):

        df_saramin = pd.read_csv("data_tmp/data_saramin.csv",encoding="utf-8-sig")

        df_jobkorea = pd.read_csv("data_tmp/data_jobkorea.csv",encoding="utf-8-sig")

        df = pd.concat([df_jobkorea, df_saramin],ignore_index=True)

        st.dataframe(df,width="stretch")


        site_count = (df["Site"].value_counts().reset_index())

        site_count.columns = ["Site","Count"]

        site_count["Ratio"] = (site_count["Count"]/ site_count["Count"].sum() * 100).round(2)

        st.dataframe(site_count,width=260,height=110)
        
        st.subheader("Recruitment Ratio")

        fig = px.pie(
            site_count,
            names="Site",
            values="Count",
            hole=0
        )

        fig.update_traces(
            textinfo="percent"
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )