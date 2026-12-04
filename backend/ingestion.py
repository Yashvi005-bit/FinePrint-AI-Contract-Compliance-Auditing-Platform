from langchain_community.document_loaders import PyMuPDFLoader

def extract_text_from_pdf(file_path:str):

    """Extracts PDF pages as langchain documents"""
    loader = PyMuPDFLoader(file_path)
    documents = loader.load()

    extracted_pages = []
    for document in documents:
        extracted_pages.append({
            "page_number": document.metadata.get("page",0)+1,
            "text" : document.page_content,
            "metadata": document.metadata
        })

    if not any(page["text"].strip() for page in extracted_pages):
        raise ValueError("No extractable text found in PDF.") 

    return extracted_pages


