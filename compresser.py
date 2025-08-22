import fitz  # PyMuPDF
import sys
import os

def compress_pdf(input_path, output_path, dpi=100):
    pdf = fitz.open(input_path)
    new_pdf = fitz.open()

    for page_number in range(len(pdf)):
        page = pdf[page_number]
        pix = page.get_pixmap(matrix=fitz.Matrix(dpi / 72, dpi / 72), colorspace=fitz.csGRAY)

        img_pdf = fitz.open()
        img_page = img_pdf.new_page(width=pix.width, height=pix.height)
        img_page.insert_image(img_page.rect, pixmap=pix)

        new_pdf.insert_pdf(img_pdf)
        img_pdf.close()

    new_pdf.save(output_path, garbage=4, deflate=True)
    new_pdf.close()
    pdf.close()
    print(f"✅ Compressed grayscale PDF saved to: {output_path}")

def process_folder(folder_path, dpi=100):
    if not os.path.exists(folder_path):
        print(f"Error: folder '{folder_path}' not found.")
        return

    pdf_files = [f for f in os.listdir(folder_path) if f.lower().endswith(".pdf")]
    if not pdf_files:
        print("No PDF files found in the folder.")
        return

    for filename in pdf_files:
        input_file = os.path.join(folder_path, filename)
        output_file = os.path.join(folder_path, f"{os.path.splitext(filename)[0]}_compressed.pdf")
        compress_pdf(input_file, output_file, dpi=dpi)


process_folder("./", dpi=20)  # You can adjust dpi here for smaller/larger output
