from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pdfplumber
import csv
from pathlib import Path
import io
from typing import Optional

app = FastAPI(title="PDF to CSV Converter")

class ConversionRequest(BaseModel):
    filepath: str
    password: Optional[str] = None

@app.post("/pdf-to-csv")
async def convert_pdf_to_csv(request: ConversionRequest):
    filepath = Path(request.filepath)
    
    # Check if file exists
    if not filepath.exists():
        raise HTTPException(status_code=404, detail="File not found")
    
    # Check if file is a PDF
    if filepath.suffix.lower() != '.pdf':
        raise HTTPException(status_code=400, detail="File must be a PDF")
    
    try:
        # Try to open the PDF with or without password
        pdf_kwargs = {}
        if request.password:
            pdf_kwargs['password'] = request.password
            
        with pdfplumber.open(filepath, **pdf_kwargs) as pdf:
            # Initialize CSV output
            output = io.StringIO()
            csv_writer = csv.writer(output)
            
            # Process each page
            for page in pdf.pages:
                # Extract tables from the page
                tables = page.extract_tables()
                
                # Write tables to CSV
                for table in tables:
                    for row in table:
                        # Clean row data (remove None values and strip whitespace)
                        cleaned_row = [str(cell).strip() if cell is not None else '' for cell in row]
                        csv_writer.writerow(cleaned_row)
            
            # Get the CSV content
            csv_content = output.getvalue()
            
            # Create output filename
            output_filepath = filepath.with_suffix('.csv')
            
            # Save CSV to file
            with open(output_filepath, 'w', newline='') as f:
                f.write(csv_content)
            
            return {
                "message": "Conversion successful",
                "output_file": str(output_filepath)
            }
            
    except pdfplumber.pdfminer.pdfdocument.PDFPasswordIncorrect:
        raise HTTPException(
            status_code=401,
            detail="PDF is encrypted and requires a password"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"An error occurred during conversion: {str(e)}"
        ) 