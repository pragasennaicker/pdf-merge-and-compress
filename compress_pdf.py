import subprocess
import sys


def compress_pdf(input_path, output_path, quality="ebook"):
    quality_map = {"screen": "/screen", "ebook": "/ebook", "printer": "/printer"}

    cmd = [
        "gs",
        "-sDEVICE=pdfwrite",
        "-dCompatibilityLevel=1.4",
        f"-dPDFSETTINGS={quality_map[quality]}",
        "-dNOPAUSE",
        "-dQUIET",
        "-dBATCH",
        f"-sOutputFile={output_path}",
        input_path,
    ]

    print("Running Ghostscript…")
    subprocess.run(cmd, check=True)
    print(f"Compressed PDF saved as: {output_path}")


if __name__ == "__main__":
    # Allow terminal arguments
    if len(sys.argv) < 3:
        print("Usage: python3 compress_pdf.py input.pdf output.pdf [quality]")
        print("Qualities: screen (max compression), ebook, printer")
        sys.exit(1)

    input_pdf = sys.argv[1]
    output_pdf = sys.argv[2]
    quality = sys.argv[3] if len(sys.argv) > 3 else "ebook"

    compress_pdf(input_pdf, output_pdf, quality)
