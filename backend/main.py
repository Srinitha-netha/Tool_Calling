
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from backend.web_tools import search_web
from backend.db_tools import database_search


app = FastAPI()


class UserQuestion(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "Tool Calling Backend is running"
    }


# General Web Search
@app.post("/web-search")
def web_search(data: UserQuestion):

    try:

        result = search_web(data.question)

        return {
            "success": True,
            "result": result
        }

    except Exception as e:

        print("Web Search Error:", repr(e))

        raise HTTPException(
            status_code=500,
            detail="Web search failed. Check backend terminal."
        )


# Database Calling
@app.post("/db-query")
def db_query(data: UserQuestion):

    try:

        result = database_search(data.question)

        return {
            "success": True,
            "result": result
        }

    except Exception as e:

        print("Database Error:", repr(e))

        raise HTTPException(
            status_code=500,
            detail="Database query failed. Check backend terminal."
        )
