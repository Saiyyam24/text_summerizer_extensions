from fastapi import FastAPI
from pydantic import BaseModel
from model import summarize_text
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

class Message(BaseModel):
    text: str

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=["chrome-extension://fikopofamkmghammafmdbdcknideicmf"],
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.post("/chat")
async def chat(message: Message):
    # Here you can implement your AI bot logic to generate a response based on the input message
    response = summarize_text(message.text)
    return {"response": response}


# To run the app, use the command: uvicorn ai_bot:app --reload

