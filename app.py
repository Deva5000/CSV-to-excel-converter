
import streamlit as st
import pandas as pd

from converter import convert_dataframe_to_excel

st.set_page_config(
    page_title="CSV to Excel Converter",
    page_icon="📊",
    layout="centered"
)

st.title("📊 CSV to Excel Converter")

st.write(
    "Upload your CSV file, preview the data, "
    "and download it as an Excel file."
)

uploaded_file = st.file_uploader(
    "Choose a CSV file",
    type=["csv"]
)

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)

        st.success("CSV uploaded successfully!")

        st.subheader("CSV Data Preview")
        st.dataframe(df, use_container_width=True)

        st.write(f"Total rows: {len(df)}")
        st.write(f"Total columns: {len(df.columns)}")

        if st.button("Convert to Excel"):
            excel_file = convert_dataframe_to_excel(df)

            output_name = (
                uploaded_file.name.rsplit(".", 1)[0] + ".xlsx"
            )

            st.success("Conversion completed successfully!")

            st.download_button(
                label="⬇️ Download Excel File",
                data=excel_file.getvalue(),
                file_name=output_name,
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )

    except Exception as error:
        st.error(f"Something went wrong: {error}")

else:
    st.info("Please upload a CSV file to get started.")
