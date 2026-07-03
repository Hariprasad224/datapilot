from unittest import result

import streamlit as st
import requests
import base64

# -------------------------------
# CONFIG
# -------------------------------
API_BASE = "http://127.0.0.1:8000"

data = requests.get(f"{API_BASE}/").json()


st.set_page_config(page_title="Data Pilot", page_icon=":bar_chart:", layout="wide",)
st.title("Data :rainbow[Pilot]")
st.write("Welcome to Data Pilot! Upload your CSV file to get started.")


# Navigation
# page = st.sidebar.button("🏡 Home")
t1 = st.sidebar.toggle("🏡 Home")
t2 = st.sidebar.toggle("📂 Data Upload")
if t2:
    st.title("Data Upload")
    st.write("Upload your CSV file to get started.")
    uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

    if uploaded_file is not None:
        # Read the uploaded CSV file
        file_bytes = uploaded_file.read()

    # 2. Encode bytes to base64 bytes, then decode to a UTF-8 string for JSON
        base64_string = base64.b64encode(file_bytes).decode("utf-8")

        # 3. Create the payload matching your backend's expected structure
        payload = {"filename": uploaded_file.name, "data": base64_string}
        
        response = requests.post(f"{API_BASE}/load_data", json=payload)

        if response.status_code == 200:
            df = response.json()
            print(df)
            nested_data = df["data"]
            preview_rows = nested_data["data"]
            col_names = nested_data["column_names"]
            total_columns = nested_data["columns"]
            total_rows = nested_data["rows"]
            st.write("Data Preview:")
            st.dataframe(preview_rows)
            st.write(f"Column Names: {col_names}")
            st.write(f"Columns: {total_columns}")
            st.write(f"Rows: {total_rows}")
        else:
            st.error("Failed to load CSV file.")
        
t3 = st.sidebar.toggle("🚧 Coming Soon")



# st.sidebar.title("Data Upload")
# st.sidebar.write("Upload your CSV file to get started.")
# uploaded_file = st.sidebar.file_uploader("Choose a CSV file", type="csv")

# if uploaded_file is not None:
#     # Read the uploaded CSV file
#     df = pd.read_csv(uploaded_file)
    
#     # Display the DataFrame
#     st.write("Data Preview:")
#     st.dataframe(df)
    
#     # Navigation
#     page = st.sidebar.selectbox("Select a page", ["Home", "About", "Contact"])
    
#     if page == "Home":
#         home.display(df)
#     elif page == "About":
#         about.display()
#     elif page == "Contact":
#         contact.display()