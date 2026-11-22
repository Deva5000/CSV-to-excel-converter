
import logging
from io import BytesIO
from pathlib import Path

import pandas as pd


logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)


def clean_dataframe(df):
    """Clean and normalize CSV data."""

    if df.empty:
        raise ValueError("The CSV file contains no data.")

    logging.info("Normalizing column names...")

    # Clean column names
    df.columns = (
        df.columns.astype(str)
        .str.strip()
        .str.replace(" ", "_", regex=False)
    )

    # Parse columns that appear to contain dates
    logging.info("Parsing date columns...")

    for column in df.columns:
        if "date" in column.lower() or "time" in column.lower():
            df[column] = pd.to_datetime(
                df[column],
                errors="coerce"
            )

    # Handle missing values
    logging.info("Cleaning missing values...")

    for column in df.columns:

        if pd.api.types.is_datetime64_any_dtype(df[column]):
            continue

        if pd.api.types.is_numeric_dtype(df[column]):

            if df[column].notna().any():
                df[column] = df[column].fillna(
                    df[column].mean()
                )
            else:
                df[column] = df[column].fillna(0)

        else:
            df[column] = df[column].fillna(
                "Not Available"
            )

    return df


def convert_csv_to_excel(input_file, output_file):
    """Convert a CSV file into an Excel file."""

    input_path = Path(input_file)
    output_path = Path(output_file)

    if not input_path.is_file():
        raise FileNotFoundError(
            f"Input file not found: {input_path}"
        )

    if input_path.suffix.lower() != ".csv":
        raise ValueError("Input file must be a CSV file.")

    if output_path.suffix.lower() != ".xlsx":
        raise ValueError("Output file must have an .xlsx extension.")

    logging.info("Reading CSV file...")

    df = pd.read_csv(input_path)

    df = clean_dataframe(df)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    logging.info("Exporting data to Excel...")

    df.to_excel(
        output_path,
        index=False,
        engine="openpyxl"
    )

    logging.info("Conversion successful!")

    return output_path


def convert_dataframe_to_excel(df):
    """Convert an uploaded DataFrame into downloadable Excel bytes."""

    cleaned_df = clean_dataframe(df.copy())

    excel_buffer = BytesIO()

    with pd.ExcelWriter(
        excel_buffer,
        engine="openpyxl"
    ) as writer:

        cleaned_df.to_excel(
            writer,
            index=False,
            sheet_name="Converted Data"
        )

    excel_buffer.seek(0)

    return excel_buffer
