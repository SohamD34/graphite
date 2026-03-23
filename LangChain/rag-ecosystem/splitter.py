from cgitb import text
import os
from typing import *
from langchain.text_splitter import *
from langchain_text_splitters import *
from langchain_core.documents import Document

def split_document(splitter:str, docs:List[Document]):
    """
    Splits a list of Document objects into smaller chunks using the specified splitter.

    Args:
        splitter (str): The name of the text splitter to use. 
            Supported values are:
                - "char": CharacterTextSplitter
                - "recursive_char": RecursiveCharacterTextSplitter
                - "markdown": MarkdownTextSplitter
                - "markdown_header": MarkdownHeaderTextSplitter
                - "json": RecursiveJsonSplitter
                - "html": HTMLHeaderTextSplitter
                - "html-semantic": HTMLSemanticPreservingSplitter
        docs (List[Document]): A list of Document objects to be split.

    Returns:
        List[Document]: A list of split Document objects.
    """

    match splitter:
        case "char":
            text_splitter = CharacterTextSplitter()
        case "recursive_char":
            text_splitter = RecursiveCharacterTextSplitter()
        case "markdown":
            text_splitter = MarkdownTextSplitter()
        case "markdown_header":
            text_splitter = MarkdownHeaderTextSplitter()
        case "json":
            text_splitter = RecursiveJsonSplitter()
        case "html":
            text_splitter = HTMLHeaderTextSplitter()
        case "html-semantic":
            text_splitter = HTMLSemanticPreservingSplitter()
    
    splits = text_splitter.split_documents(docs)
    return splits


