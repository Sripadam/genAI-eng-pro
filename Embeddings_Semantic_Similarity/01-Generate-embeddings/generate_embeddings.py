import ollama

"""
pull ollama pull nomic-embed-text command to run this file
"""

text = "I love learning python programming language"

response = ollama.embed(
    model = "nomic-embed-text",
    input = text

)

embedding = response["embeddings"][0]

print("Input text:")
print(text)

print("\nEmbedding Vector:")

print(embedding)

print("\nvector dimensions:")
print(len(embedding))

print("\n fisrt n values:")
print(embedding[:5])

print("\n OUTPUT type")
print(type(embedding))

