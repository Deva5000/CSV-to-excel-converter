# CSV to Excel Converter

A Python-based CSV to Excel Converter that allows users to convert CSV files into Excel (`.xlsx`) format using both a Command-Line Interface (CLI) and a Streamlit Web Application.

## 🚀 Features

- **CSV to Excel Conversion:** Convert CSV files into Excel format.
- **CLI Support:** Convert files directly using terminal commands.
- **Web Application:** Upload CSV files through a simple Streamlit interface.
- **Data Preview:** View uploaded CSV data before conversion.
- **Data Cleaning:** Automatically handles missing values.
- **Column Normalization:** Cleans column names by removing extra spaces and replacing spaces with underscores.
- **Date Handling:** Detects and parses date-related columns.
- **Excel Download:** Download the converted Excel file directly from the web application.
- **Error Handling:** Displays useful error messages for invalid files.

## 🛠️ Technologies Used

- Python
- Pandas
- OpenPyXL
- Streamlit
- Git and GitHub

## 📁 Project Structure

```text
Csv-to-excel-converter/
│
├── app.py              # Streamlit web application
├── main.py             # Command-line interface
├── converter.py        # Shared conversion and cleaning logic
├── requirements.txt    # Project dependencies
├── sample.csv          # Sample input dataset
├── README.md           # Project documentation
└── .gitignore          # Git ignored files
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/Csv-to-excel-converter.git
```

### 2. Navigate to the project folder

```bash
cd Csv-to-excel-converter
```

### 3. Create a virtual environment

```bash
python3 -m venv .venv
```

### 4. Activate the virtual environment

For macOS/Linux:

```bash
source .venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## 💻 Usage

### Option 1: Command-Line Interface

Run the following command:

```bash
python main.py -i sample.csv -o output.xlsx
```

- `-i`: Specifies the input CSV file.
- `-o`: Specifies the output Excel file.

The converted Excel file will be saved at the specified output location.

### Option 2: Web Application

Start the Streamlit application:

```bash
streamlit run app.py
```

Open the application in your browser at:

```text
http://localhost:8501
```

Then:

1. Upload your CSV file.
2. Preview the uploaded data.
3. Click **Convert to Excel**.
4. Download the generated Excel file.

## 🧹 Data Cleaning

The converter performs basic data cleaning automatically:

- Normalizes column names.
- Detects and parses date-related columns.
- Replaces missing numerical values with the column mean.
- Replaces missing text values with `Not Available`.
- Replaces missing values in entirely empty numerical columns with `0`.

## 📌 Example

**Input:** `sample.csv`

**Output:** `output.xlsx`

The application reads the CSV dataset, performs basic cleaning, and generates an Excel workbook.

## 🔮 Future Improvements

- Support for multiple CSV file uploads.
- Custom output filenames.
- Detailed data-cleaning reports.
- Additional data validation options.

## 👨‍💻 Author

**Devdatta Pratap Desai**

GitHub: [Your GitHub Profile](https://github.com/Deva5000)

---

⭐ If you find this project useful, consider giving it a star!