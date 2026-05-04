import fitz  # PyMuPDF
import os
import json

BASE = r"C:\Users\goel3\Downloads\CLOUD_THEORY_EXAM"

def extract_pdf(path, max_pages=None):
    try:
        doc = fitz.open(path)
        texts = []
        pages = min(len(doc), max_pages) if max_pages else len(doc)
        for i in range(pages):
            page = doc[i]
            text = page.get_text()
            texts.append(f"--- PAGE {i+1} ---\n{text}")
        doc.close()
        return "\n".join(texts)
    except Exception as e:
        return f"ERROR extracting {path}: {e}"

# Extract syllabus
print("Extracting syllabus...")
syllabus = extract_pdf(os.path.join(BASE, "Detailed-Syllabus-ESE-2026.pdf"))
with open(os.path.join(BASE, "syllabus_extracted.txt"), "w", encoding="utf-8") as f:
    f.write(syllabus)
print(f"Syllabus: {len(syllabus)} chars")

# Extract Manish PDFs - key ones for each unit
manish_files = {
    "unit3": "Unit-3.pdf",
    "unit4": "Unit-4.pdf",
    "cloud_computing": "Cloud-computing.pdf",
    "virtualization": "Virtualization.pdf",
    "distributed": "Distributed_Computing.pdf",
    "cluster": "Cluster-Computing.pdf",
    "grid": "Grid-Computing.pdf",
    "market": "Market oriented Cloud Computing.pdf",
    "openstack": "Open-stack-PPT.pdf",
    "energy": "Energy Efficient Cloud Computing.pdf",
    "garuda": "GARUDA.pdf",
}

for key, fname in manish_files.items():
    fpath = os.path.join(BASE, "MANISH", fname)
    if os.path.exists(fpath):
        print(f"Extracting MANISH/{fname}...")
        text = extract_pdf(fpath)
        out = os.path.join(BASE, f"manish_{key}.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"  -> {len(text)} chars")
    else:
        print(f"  MISSING: {fpath}")

# Extract Rajeev PDFs
rajeev_files = {
    "unit1_1": "Unit-1(1)-1.pdf",
    "unit1_2": "Unit-1(2).pdf",
    "unit1_3": "Unit-1(3).pdf",
    "unit1_4": "Unit-1(4).pdf",
    "unit2_1": "Unit-2(1).pdf",
    "unit2_2": "Unit-2(2).pdf",
    "unit3": "Unit-3.pdf",
    "unit4": "Unit-4.pdf",
}

for key, fname in rajeev_files.items():
    fpath = os.path.join(BASE, "RAJEEV", fname)
    if os.path.exists(fpath):
        print(f"Extracting RAJEEV/{fname}...")
        text = extract_pdf(fpath)
        out = os.path.join(BASE, f"rajeev_{key}.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"  -> {len(text)} chars")
    else:
        print(f"  MISSING: {fpath}")

# Punit - big PPT as PDF
punit_files = {
    "cloud_lab": "cloud lab IA.pdf",
}
for key, fname in punit_files.items():
    fpath = os.path.join(BASE, "PUNIT", fname)
    if os.path.exists(fpath):
        print(f"Extracting PUNIT/{fname}...")
        text = extract_pdf(fpath)
        out = os.path.join(BASE, f"punit_{key}.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"  -> {len(text)} chars")

print("\nDone! All extractions complete.")
