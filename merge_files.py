from PyPDF2 import PdfMerger
import os


def merge_pdfs():
    input_folder = "files"
    output_folder = "output"
    output_path = os.path.join(output_folder, "merged.pdf")

    # Create output folder if missing
    os.makedirs(output_folder, exist_ok=True)

    merger = PdfMerger()

    # Get all PDFs in alphabetical order
    files = sorted([f for f in os.listdir(input_folder) if f.lower().endswith(".pdf")])

    if not files:
        print("No PDFs found.")
        return

    for file in files:
        full_path = os.path.join(input_folder, file)
        print(f"Adding: {file}")
        merger.append(full_path)

    merger.write(output_path)
    merger.close()
    print(f"\nMerged file saved as: {output_path}")


if __name__ == "__main__":
    merge_pdfs()
