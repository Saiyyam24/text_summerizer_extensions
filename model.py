from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os
load_dotenv()

gemini_api_key = os.getenv("GEMINI_API_KEY")
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    gemini_api_key=gemini_api_key,
    max_tokens=None,
    timeout=None,
    max_retries=2,
)
def summarize_text(text):
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are a helpful assistant which summerizes the text in easy and understandable format."),
            ("human", "{input}"),
        ])

        chain = prompt | model | StrOutputParser()
        result = chain.invoke({"input":text})
        return result