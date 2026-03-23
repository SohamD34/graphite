import os
USER_AGENT = "MyApp/1.0 (Linux; Python)"
os.environ['USER_AGENT'] = USER_AGENT

import bs4
import requests
from langchain_community.document_loaders import WebBaseLoader


def load_from_source(url):
    """
    Loads documents from the specified web source URL using the WebBaseLoader.

    Args:
        url (str): The URL of the web page to load content from.

    Returns:
        tuple: A tuple containing:
            - docs (List[Document]): The loaded documents from the web page.
            - loader (WebBaseLoader): The loader instance used for loading.
    """
    loader = WebBaseLoader(
        web_path=url,
        bs_kwargs=dict(
            parse_only=bs4.SoupStrainer(
                class_=("post-content", "post-title", "post-header")
            )
        ),
    )

    docs = loader.load()
    return docs, loader