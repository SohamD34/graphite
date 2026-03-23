import os
from typing import *
from langchain_community.vectorstores import *
from langchain_core.documents import Document


def vectorstore(type: str, docs: List[Document], embed: Any):

    match type:
        case "Chroma":
            store = Chroma.from_documents(
                documents=docs,
                embedding=embed
            )
        case "FAISS":
            store = FAISS.from_documents(
                documents=docs,
                embedding=embed
            )
        case "Pinecone":
            store = Pinecone.from_documents(
                documents=docs,
                embedding=embed
            )
        case "Redis":
            store = Redis.from_documents(
                documents=docs,
                embedding=embed
            )
        case "Postgres":
            store = PGVector.from_documents(
                documents=docs,
                embedding=embed
            )