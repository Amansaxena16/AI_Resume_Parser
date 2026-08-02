# This file will check and extract data from the pdf or word. 

import os
from pypdf import PdfReader
from docx import Document

def extractPdfData(path):
    # Load your PDF file
    reader = PdfReader(path)
    data = ""
    # Loop through pages and extract text
    for page in reader.pages:
        data += page.extract_text()
        
    return data

def extractWordData(path):
    # Load the Word document
    doc = Document(path) 
    data = ""
    # Loop through and print all paragraphs
    for paragraph in doc.paragraphs:
        if paragraph.text.strip():
            data += paragraph.text + "\n"
            
    return data

def findFileType(path):    
    file_path = path
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        return extractPdfData(path)
    elif ext in [".doc", ".docx", ".xlsx"]:
        return extractWordData(path)
    else:
        return None
    
    
def extracter(path):
    
    path = input('Enter your file path: ').strip().strip("'\"")
    if not path or path ==  "":
        raise ValueError("Could not find / get file path")
    
    data = findFileType(path)
    if data is None or path ==  "":
        return None
    
    return data