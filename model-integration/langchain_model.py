import os
from dotenv import load_dotenv
load_dotenv()


from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

from openai import (
    APIConnectionError,
    RateLimitError,
    APITimeoutError,
    AuthenticationError
)

api_key = os.getenv("GROK_API_KEY")

if not api_key:
    raise ValueError ("GROK_API_KEY is missing.")


model = ChatGroq(
       model="openai/gpt-oss-20b",
        api_key=api_key,
        temperature=0.3
)

prompt = ChatPromptTemplate.from_messages(
    [
        (
           "system",
        "you are teacher using romantic words explain me. explain in 50 words" 
        ),
        (
            "human",
            "Explain what is python language"
        )
    ]
)

chain = prompt | model 

try:
    response = chain.invoke({
        "topic": "python decorator"
    })
    if not response.content:
        print("No Response from Grok API")
    else:
        print("Generated Answer")
        print(response.content)
except AuthenticationError:
    print("Authentication falied. Check your api_key")
except RateLimitError:
    print("Rate limit exceeded. Try again later")
except APITimeoutError:
    print("Timeout exceeded. Try again later")
except APIConnectionError:
    print("Connection error. Try again later")
except Exception as e:
    print("Exception Type:", type(e).__name__)
    print("Exception Module:", type(e).__module__)
    print("Error Message:", str(e))