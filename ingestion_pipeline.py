import os
from langchain_community.document_loaders import TextLoader, DirectoryLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from dotenv import load_dotenv

load_dotenv() # load the environment variables from the .env file 


"""
TextLoader: Loads a single text file into a list of documents
DirectoryLoader: Loads all text files in a directory into a list of documents
CharacterTextSplitter: Splits a document into a list of documents
OpenAIEmbeddings: Embeds a document into a list of embeddings
Chroma: Stores a list of embeddings in a vector database
load_dotenv(): Loads the environment variables from the .env file
"""

