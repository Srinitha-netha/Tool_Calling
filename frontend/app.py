
import streamlit as st
import requests
import pandas as pd
import ast
import json

BACKEND_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Tool Calling Application",
    page_icon="🔍",
    layout="centered"
)

st.title("Tool Calling Application")
st.write("Choose what you want to search.")


# Web Search Dialog
@st.dialog("Web Search")
def web_search_dialog():

    question = st.text_input(
        "Enter your question",
        placeholder="Example: What is the current weather in Hyderabad?"
    )

    if st.button("Search", key="web_search"):

        if question.strip():

            with st.spinner("Searching..."):

                try:
                    response = requests.post(
                        f"{BACKEND_URL}/web-search",
                        json={"question": question},
                        timeout=90
                    )

                    response.raise_for_status()
                    data = response.json()
                    result = data["result"]

                    st.success("Search completed!")
                    st.subheader("AI Generated Answer")

                    answer = result["answer"]

                    if isinstance(answer, list):
                        for item in answer:
                            if isinstance(item, dict) and item.get("type") == "text":
                                st.markdown(item.get("text", ""))
                    elif isinstance(answer, str):
                        st.markdown(answer)

                    st.divider()

                    st.subheader("Sources")

                    for i, source in enumerate(result.get("sources", []), start=1):
                        st.markdown(
                            f"{i}. [{source['title']}]({source['url']})"
                        )

                except requests.RequestException as e:
                    st.error(f"Error: {e}")

        else:
            st.warning("Please enter a question.")


# Database Dialog
@st.dialog("Database Calling")
def database_dialog():

    question = st.text_input(
        "Enter your database question",
        placeholder="Example: I need students who secured 75 marks and above"
    )

    if st.button("Search", key="db_search"):

        if question.strip():

            with st.spinner("Fetching database records..."):

                try:
                    response = requests.post(
                        f"{BACKEND_URL}/db-query",
                        json={"question": question},
                        timeout=90
                    )

                    response.raise_for_status()

                    result = response.json()["result"]

                    st.success("Database search completed!")

                    # Generated SQL
                    st.subheader("Generated SQL Query")

                    st.code(
                        result["generated_sql"],
                        language="sql"
                    )

                    # Database Results
                    st.subheader("Database Results")

                    records = result["result"]

                    # Convert string result into Python data
                    if isinstance(records, str):
                        try:
                            records = json.loads(records)
                        except (ValueError, TypeError):
                            try:
                                records = ast.literal_eval(records)
                            except (ValueError, SyntaxError):
                                records = None

                    # Display records in table
                    if isinstance(records, list) and len(records) > 0:

                        df = pd.DataFrame(records)

                        st.dataframe(
                            df,
                            use_container_width=True,
                            hide_index=True
                        )

                        st.success(f"Total records found: {len(df)}")

                    elif isinstance(records, list) and len(records) == 0:
                        st.info("No matching student records found.")

                    elif isinstance(records, dict):
                        df = pd.DataFrame([records])

                        st.dataframe(
                            df,
                            use_container_width=True,
                            hide_index=True
                        )

                    else:
                        st.warning("Could not convert the database result into a table.")
                        st.write(records)

                except requests.RequestException as e:
                    st.error(f"Error: {e}")

                except Exception as e:
                    st.error(f"Unable to display results: {e}")

        else:
            st.warning("Please enter a question.")


# Main Buttons
col1, col2 = st.columns(2)

with col1:
    if st.button("🌐 Web Search", use_container_width=True):
        web_search_dialog()

with col2:
    if st.button("🗄️ DB Calling", use_container_width=True):
        database_dialog()
