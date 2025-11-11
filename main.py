from fastapi import FastAPI
import pandas as pd
from pydantic import BaseModel
from llm import *
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

app=FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def read_root():
    return FileResponse("static/index.html")

class BaseQuery(BaseModel):
    question : str

def load_dataset():
    global df
    df=pd.read_csv('matches.csv')
    df['city'] = df['city'].fillna('unknown')
    df['winner'] = df['winner'].fillna('unknown')
    df['player_of_match'] = df['player_of_match'].fillna('unknown')
    df['umpire1'] = df['winner'].fillna('unknown')
    df['umpire2'] = df['winner'].fillna('unknown')
    df.drop('umpire3',axis=1,inplace=True)
    df['date'] = pd.to_datetime(df['date'],format='%d-%m-%Y')
    return df

load_dataset()

@app.post("/ask")
def ask(query: BaseQuery):
    q = query.question
    columns = df.columns.tolist()
    code = generate_code(q,columns)

    c=compile(code,"<string>","exec")
    local_vars = {'df':df.copy()}
    exec(c,{},local_vars)
    result = local_vars.get("result", "Code executed but no variable named 'result' was returned.")

    return {
        "question:":q,
        "generated_code:":code,
        "result:":str(result)
    }






