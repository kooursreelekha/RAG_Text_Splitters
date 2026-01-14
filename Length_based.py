from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

loader=PyPDFLoader("Sample_pdf.pdf")

text=loader.load()

splitter=CharacterTextSplitter(
    chunk_size=50,
    chunk_overlap=0,
    separator=""
)

result=splitter.split_documents(text) # for dealing with documents
                                      #split_text for dealing with text

print(result[1].page_content)