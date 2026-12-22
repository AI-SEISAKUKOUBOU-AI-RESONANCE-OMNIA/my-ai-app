import sqlite3
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from openai import OpenAI
app=FastAPI()
client=OpenAI()
model_name="gpt-6.2-astra"
db_name="memos.db"
instructions="あなたは、学習メモを整理する係です。メモを一文で要約し、タグを3つまで付け、次にやることを一文で書いてください。メモに書かれていないことは足さないでください。次にやることがメモに書かれていない時は、「なし」と書いてください。"
con = sqlite3.connect(db_name)
con.execute("CREATE TABLE IF NOT EXISTS memos (memo TEXT, summary TEXT, tags TEXT, next_action TEXT)")
con.commit()
con.close()
def summarize(text):
    response = client.responses.parse(model=model_name,instructions=instructions,input=text,text_format=MemoResult)
    return response.output_parsed
def save_memo(text,result):
    con = sqlite3.connect(db_name)
    con.execute("INSERT INTO memos VALUES(?,?,?,?)", (text,result.summary,",".join(result.tags),result.next_action))
    con.commit()
    con.close()
class Memo(BaseModel):
    text:str
class MemoResult(BaseModel):    
    summary:str  
    tags:list[str]
    next_action:str
@app.get("/hello")
def read_root():
    return{"message":"今日はいい天気"}
@app.get("/")
def read_index():
    return FileResponse("index.html")
@app.post("/memos")
def create_memo(memo:Memo):
    result = summarize(memo.text)
    save_memo(memo.text,result)
    return{"memo":memo.text,"summary":result.summary,"tags":result.tags,"next_action":result.next_action}
@app.get("/memos")
def list_memos():
    con = sqlite3.connect(db_name)
    rows =con.execute("SELECT*FROM memos").fetchall()
    con.close()
    memos = []
    for row in rows:
        memos.append({"memo":row[0], "summary":row[1],"tags":row[2], "next_action":row[3]}) 
    return memos
