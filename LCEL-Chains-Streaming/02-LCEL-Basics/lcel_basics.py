from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

model = ChatOllama(
        model="qwen2.5:3b",
        temperature=0.3
    )

prompt = ChatPromptTemplate.from_template(

    "Explain {topic} in simple words with one practical example"
)

parser = StrOutputParser()

chain = prompt | model | parser

response = chain.invoke({
    "topic": "Artificial Intelligence"
})

print("response", response)

print("\n Output type: ")
print(type(response))