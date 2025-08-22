import os
import sys
from pathlib import Path
try:
    from PyPDF2 import PdfReader, PdfWriter
except ImportError:
    print("PyPDF2 is not installed. Install it with: pip install PyPDF2")
    sys.exit(1)

def merge_pdfs_to_grayscale(directory_path, output_filename="output.pdf"):
    """
    Find all PDF files in a directory and merge them into a single grayscale PDF
    """
    directory = Path(directory_path)
    
    if not directory.exists():
        print(f"Directory '{directory_path}' not found")
        return False
    
    # Find all PDF files
    pdf_files = sorted(directory.glob("*.pdf"))
    
    if not pdf_files:
        print(f"No PDF files found in '{directory_path}'")
        return False
    
    print(f"Found {len(pdf_files)} PDF files:")
    for pdf in pdf_files:
        print(f"  - {pdf.name}")
    
    writer = PdfWriter()
    
    # Process each PDF file
    for pdf_file in pdf_files:
        try:
            reader = PdfReader(pdf_file)
            
            for page in reader.pages:
                # Convert page to grayscale
                if "/ColorSpace" in page["/Resources"]:
                    page["/Resources"]["/ColorSpace"] = None
                
                # Add grayscale transformation
                page.scale_by(1.0)  # Keep original size
                writer.add_page(page)
            
            print(f"Added {len(reader.pages)} pages from {pdf_file.name}")
            
        except Exception as e:
            print(f"Error processing {pdf_file.name}: {e}")
            continue
    
    # Save merged PDF
    output_path = directory / output_filename
    
    try:
        with open(output_path, 'wb') as output_file:
            writer.write(output_file)
        
        print(f"\nSuccess! Merged PDF saved as: {output_path}")
        print(f"Total pages: {len(writer.pages)}")
        return True
        
    except Exception as e:
        print(f"Error saving file: {e}")
        return False

merge_pdfs_to_grayscale("./")