from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI
app=FastAPI()
client=OpenAI()
model_name="gpt-6.2-astra"
instructions="あなたは、学習メモを要約する係です。メモを一文で要約してください。メモに書かれていないことは足さないでください。"
def summarize(text):
    response = client.responses.create(model=model_name,instructions=instructions,input=text)
    return response.output_text
class Memo(BaseModel):
    text:str
@app.get("/hello")
def read_root():
    return{"message":"今日はいい天気"}

@app.post("/memos")
def create_memo(memo:Memo):
    summary = summarize(memo.text)
    return{"memo":memo.text,"summary":summary}  