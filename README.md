# PDF to CSV Converter

A FastAPI application that converts PDF files to CSV format, with support for encrypted PDFs.

## Features

- Convert PDF tables to CSV format
- Support for encrypted PDFs with password protection
- Automatic validation of file existence and format
- Error handling for various scenarios

## Setup

1. Create a virtual environment:
```bash
python3.11 -m venv venv
source venv/bin/activate  # On Unix/macOS
# or
.\venv\Scripts\activate  # On Windows
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
uvicorn app:app --reload
```

The server will start at `http://localhost:8000`

## API Usage

### Convert PDF to CSV

**Endpoint:** `POST /pdf-to-csv`

**Request Body:**
```json
{
    "filepath": "/path/to/your/file.pdf",
    "password": "optional_password"  // Include only if PDF is encrypted
}
```

**Response:**
```json
{
    "message": "Conversion successful",
    "output_file": "/path/to/your/file.csv"
}
```

**Error Responses:**
- 404: File not found
- 400: Invalid file format (not a PDF)
- 401: PDF is encrypted and requires a password
- 500: Other conversion errors

## Notes

- The application expects absolute file paths
- The CSV file will be created in the same directory as the input PDF
- All tables from the PDF will be extracted and combined into a single CSV file
- Empty cells in tables will be preserved as empty strings in the CSV 