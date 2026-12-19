from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

model = ChatOllama(
    model = "qwen2.5:3b",
    temperature= 0.3
)

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "you are a helpful learning assistant."
            "Help students understand technical topics"
        ),
        (
            "human",
            "Explain this topic simply: {topic}"
        )
    ]
)

chain = prompt | model

topic = input("Enter topic to learn")

if not topic:
    print("Please enter a valid topic")
else:
    response = chain.invoke({
        "topic": topic
    })

    print("Generated Response")
    print("--"* 30)
    print(response.content)