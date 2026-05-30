import argparse
from pathlib import Path
import sys
import os
from langchain_community.document_loaders import PyPDFLoader


def clean_text(text):

    cleaned_text = text.replace("\n", " ").replace("\r", " ").strip()


    return cleaned_text

def ingest_file(filepath):

    print(f"Ingesting file: {filepath}")
    loader = PyPDFLoader(filepath)
    docs = loader.load()

    """ print(docs[0].page_content)
    print(docs[0].metadata) """
    
    cleaned_docs = [clean_text(doc.page_content) for doc in docs]




    print(f"Total pages loaded: {len(docs)}")
    if len(docs) > 51:
        print(f"\nPage 52 content:\n{docs[51].page_content}")


def main():

    #Instantiate the argument parser
    parser = argparse.ArgumentParser(description="A script that ingests a PDF file and prints its content and metadata.")
    
    #adding the file path as an argument
    parser.add_argument(
        "file_path",
        type=str,
        help="The path to the PDF file you want to ingest."
    )

    args = parser.parse_args()
    filepath = args.file_path

    if not os.path.isfile(filepath):
        print(f"Error: The file '{filepath}' does not exist.")
    
    else:
        print(f"File '{filepath}' found. Proceeding with ingestion...")
        ingest_file(filepath)
    
if __name__ == "__main__":    main()