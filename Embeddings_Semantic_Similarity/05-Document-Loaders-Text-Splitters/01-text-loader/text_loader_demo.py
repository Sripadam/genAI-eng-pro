from langchain_community.document_loaders import  TextLoader

loader = TextLoader("sample.txt")

documents = loader.load()

print("Number of documents:", len(documents))

print("\n Document contetn:")

print(documents[0].page_content)

print("\n Document metadata:")

print(documents[0].metadata)

