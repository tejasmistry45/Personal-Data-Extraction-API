from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
import os
import uuid
from data_extractor import PersonalDataExtractor
from data_models import PersonalData, MaskedPersonalData

app = FastAPI(title="Personal Data Extraction API", version="1.0.0")

# Global storage for extracted data (in production, use a database)
extracted_data_store = {}
extractor = PersonalDataExtractor()

# Ensure upload directory exists
os.makedirs("uploaded_files", exist_ok=True)

@app.post("/upload")
async def upload_pdf_file(file: UploadFile = File(...)):
    """
    Endpoint 1: Upload PDF file and extract personal data
    """
    try:
        # Validate file type
        if not file.filename.endswith('.pdf'):
            raise HTTPException(status_code=400, detail="Only PDF files are allowed")
        
        # Generate unique filename
        file_id = str(uuid.uuid4())
        file_path = f"uploaded_files/{file_id}_{file.filename}"
        
        # Save uploaded file
        with open(file_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)
        
        # Extract data from PDF
        personal_data = extractor.process_pdf_file(file_path)
        
        # Store extracted data
        extracted_data_store[file_id] = personal_data
        
        # Clean up uploaded file (optional)
        os.remove(file_path)
        
        return {
            "message": "File uploaded and processed successfully",
            "file_id": file_id,
            "extraction_status": "success"
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Processing error: {str(e)}")

@app.get("/show-data/{file_id}")
async def show_structured_data(file_id: str):
    """
    Endpoint 2: Show all extracted data in structured format
    """
    try:
        if file_id not in extracted_data_store:
            raise HTTPException(status_code=404, detail="File data not found")
        
        personal_data = extracted_data_store[file_id]
        
        return {
            "file_id": file_id,
            "extraction_timestamp": "2024-01-01T00:00:00Z",  # In production, store actual timestamp
            "personal_data": personal_data.dict(),
            "data_classification": "SENSITIVE - Contains PII"
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving data: {str(e)}")

@app.get("/show-masked/{file_id}")
async def show_masked_data(file_id: str):
    """
    Endpoint 3: Show data with sensitive information masked
    """
    try:
        if file_id not in extracted_data_store:
            raise HTTPException(status_code=404, detail="File data not found")
        
        personal_data = extracted_data_store[file_id]
        masked_data = MaskedPersonalData.from_personal_data(personal_data)
        
        return {
            "file_id": file_id,
            "extraction_timestamp": "2024-01-01T00:00:00Z",
            "masked_personal_data": masked_data.dict(),
            "data_classification": "SANITIZED - PII Masked",
            "masking_applied": [
                "Email addresses partially masked",
                "Phone numbers partially masked", 
                "Aadhaar numbers partially masked",
                "Addresses partially masked"
            ]
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving masked data: {str(e)}")

@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Personal Data Extraction API",
        "version": "1.0.0",
        "endpoints": [
            "POST /upload - Upload PDF file",
            "GET /show-data/{file_id} - Show structured data",
            "GET /show-masked/{file_id} - Show masked data"
        ]
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "personal-data-extractor"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
