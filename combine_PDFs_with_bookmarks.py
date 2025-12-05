import os
import fitz  # PyMuPDF
from collections import defaultdict

# === USER INPUT ===
source_folder = r"C:\Users\arunvignesh\Desktop\New folder (2)\PDFs"
destination_folder = r"C:\Users\arunvignesh\Desktop\New folder (2)\to be sent after correction"

# === GROUP FILES BY CALC ID ===
calc_groups = defaultdict(list)

for filename in os.listdir(source_folder):
    if filename.lower().endswith(('.pdf',' ')):
        calc_id = filename.split('_')[0]  # Get part before underscore
        calc_id = calc_id.split(' ')[0]  # Get part before underscore
        calc_groups[calc_id].append(filename)

# === MERGE EACH GROUP INTO A SINGLE PDF WITH BOOKMARKS ===
for calc_id, files in calc_groups.items():
    merged_pdf = fitz.open()
    toc = []
    page_count = 0

    for file in sorted(files):
        file_path = os.path.join(source_folder, file)
        with fitz.open(file_path) as pdf:
            merged_pdf.insert_pdf(pdf)
            title = os.path.splitext(file)[0]
            toc.append([1, title, page_count + 1])
            page_count += pdf.page_count

    merged_pdf.set_toc(toc)
    output_path = os.path.join(destination_folder, f"{calc_id}.pdf")
    merged_pdf.save(output_path)
    merged_pdf.close()

print("✅ All calc reports merged successfully with bookmarks.")