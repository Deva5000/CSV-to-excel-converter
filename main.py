
import argparse
import logging

from converter import convert_csv_to_excel


def main():
    parser = argparse.ArgumentParser(
        description="CSV to Excel Converter"
    )

    parser.add_argument(
        "-i", "--input",
        required=True,
        help="Path of the input CSV file"
    )

    parser.add_argument(
        "-o", "--output",
        default="output.xlsx",
        help="Path of the output Excel file"
    )

    args = parser.parse_args()

    try:
        output_path = convert_csv_to_excel(
            args.input,
            args.output
        )

        print(f"\nExcel file created successfully: {output_path}")

    except Exception as error:
        logging.error(error)


if __name__ == "__main__":
    main()
