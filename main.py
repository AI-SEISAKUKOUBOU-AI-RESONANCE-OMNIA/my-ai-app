from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI
app=FastAPI()
client=OpenAI()
model_name="gpt-6.2-astra"
instructions="あなたは、学習メモを整理する係です。メモを一文で要約し、タグを3つまで付け、次にやることを一文で書いてください。メモに書かれていないことは足さないでください。次にやることがメモに書かれていない時は、「なし」と書いてください。"
def summarize(text):
    response = client.responses.parse(model=model_name,instructions=instructions,input=text,text_format=MemoResult)
    return response.output_parsed
class Memo(BaseModel):
    text:str
class MemoResult(BaseModel):    
    summary:str  
    tags:list[str]
    next_action:str
@app.get("/hello")
def read_root():
    return{"message":"今日はいい天気"}

@app.post("/memos")
def create_memo(memo:Memo):
    result = summarize(memo.text)
    return{"memo":memo.text,"summary":result.summary,"tags":result.tags,"next_action":result.next_action}