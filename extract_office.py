import os
import glob
from docx import Document
from pptx import Presentation

def extract_docx(file_path):
    try:
        doc = Document(file_path)
        return "\n".join([para.text for para in doc.paragraphs])
    except Exception as e:
        return f"Error reading DOCX {file_path}: {e}"

def extract_pptx(file_path):
    try:
        prs = Presentation(file_path)
        text_runs = []
        for i, slide in enumerate(prs.slides):
            text_runs.append(f"\n--- SLIDE {i+1} ---")
            for shape in slide.shapes:
                if hasattr(shape, "text"):
                    text_runs.append(shape.text)
        return "\n".join(text_runs)
    except Exception as e:
        return f"Error reading PPTX {file_path}: {e}"

def main():
    docx_files = glob.glob("**/*.docx", recursive=True)
    pptx_files = glob.glob("**/*.pptx", recursive=True)
    
    os.makedirs("extracted_text/office", exist_ok=True)
    
    with open("extracted_text/office/office_extracted.txt", "w", encoding="utf-8") as out:
        for f in docx_files:
            print(f"Extracting {f}...")
            out.write(f"=== FILE: {f} ===\n")
            out.write(extract_docx(f))
            out.write("\n\n")
            
        for f in pptx_files:
            print(f"Extracting {f}...")
            out.write(f"=== FILE: {f} ===\n")
            out.write(extract_pptx(f))
            out.write("\n\n")

if __name__ == "__main__":
    main()
