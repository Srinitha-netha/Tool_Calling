# Tool Calling Application

An AI-powered application that allows users to interact with the web and databases using natural language. Instead of writing search queries or SQL commands manually, users can simply ask questions and receive meaningful results.

## Features

### 1. Web Search
- Search for information on general topics.
- Uses Tavily to retrieve relevant web information.
- Uses Gemini AI to generate clear, summarized answers.
- Displays relevant source links.

### 2. Database Calling
- Ask questions about database records using natural language.
- Converts natural-language questions into SQL queries.
- Executes generated SQL queries on a Supabase PostgreSQL database.
- Displays database results in a structured table.

## Technologies Used

| Category | Technologies |
|---|---|
| Frontend | Streamlit |
| Backend | FastAPI |
| AI Model | Google Gemini |
| LLM Framework | LangChain |
| Web Search | Tavily |
| Database | Supabase PostgreSQL |
| Database Connection | SQLAlchemy |
| Programming Language | Python |

## Project Structure

```text
Tool_Calling/
│
├── backend/
│   ├── __init__.py
│   ├── main.py
│   ├── web_tools.py
│   └── db_tools.py
│
├── frontend/
│   └── main.py
│
├── .env
├── .gitignore
└── requirements.txt
```

## How It Works

### Web Search Workflow

1. User enters a question in the Streamlit application.
2. Streamlit sends the question to the FastAPI backend.
3. Tavily searches the web for relevant information.
4. Gemini processes the retrieved information.
5. The application displays the generated answer and source links.

### Database Calling Workflow

1. User enters a database-related question.
2. FastAPI receives the question.
3. LangChain and Gemini generate an SQL query.
4. The SQL query is executed against the Supabase PostgreSQL database.
5. The retrieved records are displayed in a Streamlit table.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Srinitha-netha/Tool_Calling.git
cd Tool_Calling
```

### 2. Create a Virtual Environment

```bash
python -m venv env
```

Activate it on Windows:

```bash
env\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory.

Add the following variables:

```env
GEMINI_API_KEY=your_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key
SUPABASE_DB_URL=your_supabase_database_url
```

Replace the placeholders with your actual credentials.

### 5. Run the FastAPI Backend

From the project root directory:

```bash
uvicorn backend.main:app --reload
```

Backend runs at:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 6. Run the Streamlit Frontend

Open another terminal, activate the virtual environment, and run:

```bash
streamlit run frontend/main.py
```

## Environment Variables

| Variable | Purpose |
|---|---|
| GEMINI_API_KEY | Access Google Gemini |
| TAVILY_API_KEY | Access Tavily Search |
| SUPABASE_DB_URL | Connect to Supabase PostgreSQL |

**Note:** Never upload your `.env` file or expose API keys and database credentials in a public repository.

## Deployment

The FastAPI backend can be deployed using Render.

**Render Start Command:**

```bash
uvicorn backend.main:app --host 0.0.0.0 --port $PORT
```

Configure the required environment variables in the Render dashboard.

## Future Enhancements

- Support for additional database tables.
- Improved SQL query validation and security.
- Better error handling and response formatting.
- Conversation history and chat management.

## Author

**Srinitha Guduri**

GitHub: [Srinitha-netha](https://github.com/Srinitha-netha)