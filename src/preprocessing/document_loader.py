"""
Document Loader Module (Dataset Flexibility Enabled).
Reads all .txt documents dynamically from any specified folder path,
handling arbitrary file names, document counts (N), and natural numeric sorting.
"""
import os
import re
from typing import Dict
from src.contracts import DocumentsContract


def _natural_sort_key(s: str):
    """Sort strings with embedded numbers naturally (e.g. d1, d2, ..., d9, d10)."""
    return [int(text) if text.isdigit() else text.lower() for text in re.split(r'(\d+)', s)]


def load_documents(data_path: str = "data") -> DocumentsContract:
    """
    Dynamically loads all .txt files from the specified directory.
    Supports any document count (N) and arbitrary file naming conventions.
    Extracts document ID from filename (e.g. 'd1.txt' -> 'd1', 'report_A.txt' -> 'report_A').
    
    Args:
        data_path: Path to the directory containing text documents (.txt).
        
    Returns:
        Dictionary mapping doc_id to document text content.
        
    Raises:
        FileNotFoundError: If the data_path does not exist or has no .txt files.
        ValueError: If any document is empty.
    """
    if not os.path.exists(data_path):
        raise FileNotFoundError(f"Data directory not found: '{data_path}'")

    # Discover all .txt files in the folder
    all_files = [f for f in os.listdir(data_path) if f.lower().endswith(".txt")]

    if not all_files:
        raise FileNotFoundError(f"No .txt documents found in '{data_path}'")

    # Natural sorting so d1, d2, ... d10, d11 are in proper sequential order
    all_files.sort(key=_natural_sort_key)

    documents: DocumentsContract = {}

    for file_name in all_files:
        file_path = os.path.join(data_path, file_name)
        doc_id = os.path.splitext(file_name)[0]

        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read().strip()

        if not content:
            raise ValueError(f"Document '{file_name}' in '{data_path}' is empty!")

        documents[doc_id] = content

    return documents
