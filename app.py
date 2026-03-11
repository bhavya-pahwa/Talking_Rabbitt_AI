import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Talking Rabbitt AI")
st.write("Ask questions about your business data using natural language.")

uploaded_file = st.file_uploader("Upload your CSV dataset")

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")
    st.dataframe(df)

    question = st.text_input("Ask a business question")

    if question:

        st.subheader("AI Insight")

        if "revenue" in question.lower():

            result = df.groupby("Region")["Revenue"].sum()
            highest = result.idxmax()

            st.write(f"{highest} region generated the highest revenue.")

            fig, ax = plt.subplots()
            result.plot(kind="bar", ax=ax)

            st.pyplot(fig)

        else:
            st.write("Try asking about revenue by region.")