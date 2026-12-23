# Enhanced PDF Merger Tool

A Python utility that validates input PDF files, automatically detects and removes visually blank pages, and merges multiple PDFs into a single clean document—with timed processing logs for easy performance tracing.

## Features
- **Input Validation:** Verifies file paths, extensions, and readability before processing to prevent mid-run crashes.
- **Visual Blank-Page Detection:** Uses **PyMuPDF (`fitz`)** pixel-uniformity thresholding instead of text-only checks, so scanned pages (which lack a text layer) are preserved accurately.
- **Clean Merging:** Consolidates all valid non-blank pages into a single output PDF using **PyPDF2**.
- **Execution Timing Logs:** Tracks per-file and total processing times to monitor latency on larger batches.

## Tech Stack
- **Python 3.8+**
- `PyPDF2` — PDF reading and merging
- `PyMuPDF` (`fitz`) — Rendering pages to pixmaps for pixel-level blank-page detection
- Standard Library: `os`, `time`

## Installation
```bash
git clone [https://github.com/](https://github.com/)<your-username>/enhanced-pdf-merger.git
cd enhanced-pdf-merger
pip install PyPDF2 PyMuPDF
