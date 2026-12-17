
import os
import re
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.utilities import SQLDatabase
from langchain_classic.chains import create_sql_query_chain
from fastapi.encoders import jsonable_encoder


# Load environment variables
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
DATABASE_URL = os.getenv("SUPABASE_DB_URL")

if not GEMINI_API_KEY:
    raise ValueError("Gemini API key not found")

if not DATABASE_URL:
    raise ValueError("Supabase database URL not found")


# Gemini model
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=GEMINI_API_KEY
)


# Database connection
db = SQLDatabase.from_uri(
    DATABASE_URL,
    include_tables=["students"]
)

engine = create_engine(DATABASE_URL)


# SQL generation chain
sql_chain = create_sql_query_chain(
    llm,
    db,
    k=50
)


# Database search function
def database_search(question):

    # Add instructions for correct SQL generation
    formatted_question = f"""
    Generate a PostgreSQL SELECT query for the students table.

    Rules:
    1. Use only the students table.
    2. If the user says above or and above, use >=.
    3. If the user says below or and below, use <=.
    4. If the user says greater than, use >.
    5. If the user says less than, use <.
    6. If the user says exactly, use =.
    7. Return only SELECT queries.
    8. Do not generate INSERT, UPDATE, DELETE or DROP queries.

    User question: {question}
    """

    # Generate SQL
    generated_query = sql_chain.invoke({
        "question": formatted_question,
        "table_names_to_use": ["students"]
    })

    print("Generated SQL:", generated_query)

    # Clean SQL response
    query = generated_query.strip()

    query = re.sub(
        r"^```sql\s*",
        "",
        query,
        flags=re.IGNORECASE
    )

    query = re.sub(r"^```\s*", "", query)
    query = re.sub(r"\s*```$", "", query)

    if "SQLQuery:" in query:
        query = query.split("SQLQuery:", 1)[1].strip()

    query = query.rstrip(";").strip()

    # Validate SQL
    if not re.match(r"^SELECT\b", query, re.IGNORECASE):
        raise ValueError("Only SELECT queries are allowed")

    if ";" in query or "--" in query or "/*" in query:
        raise ValueError("Invalid SQL query")

    forbidden = re.compile(
        r"\b(INSERT|UPDATE|DELETE|DROP|ALTER|CREATE|TRUNCATE|"
        r"GRANT|REVOKE|COPY|CALL|EXECUTE)\b",
        re.IGNORECASE
    )

    if forbidden.search(query):
        raise ValueError("Modification queries are not allowed")

    # Execute SQL and fetch records
    with engine.connect() as connection:
        rows = connection.execute(text(query)).mappings().all()

    result = [dict(row) for row in rows]

    # Convert database values into JSON-compatible values
    result = jsonable_encoder(result)

    # Print records in backend terminal
    print("Database Records:", result)

    # Return structured response
    return {
        "question": question,
        "generated_sql": query,
        "result": result
    }
