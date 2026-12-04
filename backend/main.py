from fastapi import FastAPI, UploadFile, File , HTTPException
from fastapi.middleware.cors import CORSMiddleware
from clause_extraction import extract_clauses
import tempfile
import os

from ingestion import extract_text_from_pdf

app = FastAPI(
    title = "FinePrint AI",
    description= "AI-powered Contract and Compliance Auditor",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"], 
    allow_headers=["*"]
)

@app.get("/")
async def root():
    return{
        "message" : "Welcome to FinePrint AI"
    }


@app.get("/health")
async def health_check():
    return{
        "status" : "healthy",
        "application" : "FinePrint"
    }


@app.post("/documents/upload")
async def upload_document(file: UploadFile = File(...)):

    # Check file extension
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    # Read uploaded file (maximum 20 MB)
    pdf_bytes = await file.read(20 * 1024 * 1024 + 1)

    if len(pdf_bytes) > 20 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="PDF size must not exceed 20 MB."
        )

    # Validate PDF signature
    if not pdf_bytes.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file."
        )

    temp_file_path = None

    try:
        # Create a temporary PDF file
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as temp_file:

            temp_file.write(pdf_bytes)
            temp_file_path = temp_file.name

        # Extract PDF text
        pages = extract_text_from_pdf(temp_file_path)
        clauses = extract_clauses(pages)

        return {
            "message": "PDF uploaded and processed successfully!",
            "filename": file.filename,
            "total_pages": len(pages),
            "pages": pages,
             "clauses": clauses
        }

    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error))

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Something went wrong while processing the PDF."
        )

    finally:
        # Delete temporary PDF
        if temp_file_path and os.path.exists(temp_file_path):
            os.remove(temp_file_path)
