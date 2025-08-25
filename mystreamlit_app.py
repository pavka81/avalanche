# mystreamlit_app.py
# this is a copy of the M1L3V1_pavel.py script to be published in Streamlit Sharing



# import packages
import streamlit as st
import pandas as pd
import re
import os


def clean_text(text):

    # Remove punctuation using regex, lowercase, and strip whitespace
    text = re.sub(r'[^\w\s]', '', text)
    text = text.lower()
    text = text.strip()
    return text

# Helper function to get dataset path
def get_dataset_path():
    # Get the current script directory
    current_dir = os.path.dirname(os.path.abspath(__file__))
    # Construct the path to the CSV file
    csv_path = os.path.join(current_dir, "data", "customer_reviews.csv")
    return csv_path

st.title("Hello Nancy, GenAI!")
st.write("This is your GenAI-powered data processing app.")

# despliega 2 botones uno al lado de otro
col1, col2 = st.columns(2)

with col1: 
    if st.button("Load Data"):
        try:
            csv_path = get_dataset_path()
            st.session_state["df"]= pd.read_csv(csv_path)
            st.success("Data loaded successfully!")
        except FileNotFoundError:
            st.error("File not found.")
    
with col2:
    if st.button("Parse Reviews"):
        st.session_state["df"]["CLEANED_SUMMARY"] = st.session_state["df"]["SUMMARY"].apply(clean_text)
        st.success("Reviews parsed successfully!")

# display code
if "df" in st.session_state:
    st.subheader("Filter by product")
    product = st.selectbox("Select a product", ["All products"] + list(st.session_state["df"]["PRODUCT"].unique()))
    st.subheader(f"Dataset Previews ")

    if product != "All products":
        filtered_df = st.session_state["df"][st.session_state["df"]["PRODUCT"] == product]
    else:
        filtered_df = st.session_state["df"]

    st.dataframe(filtered_df.head())


    st.subheader("Sentiment score by Product")
    grouped = st.session_state["df"].groupby(["PRODUCT"])["SENTIMENT_SCORE"].mean()
    st.bar_chart(grouped)