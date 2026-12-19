import os

import streamlit as st
from google import genai
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="DickensTech SQL Query Generator", page_icon=":robot:")

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
MODEL = "gemini-3.1-flash-lite" 

def generate(prompt: str) -> str:
    response = client.models.generate_content(model=MODEL, contents=prompt)
    return response.text or ""


def clean_sql(text: str) -> str:
    return text.replace("```sql", "").replace("```", "").strip()


col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.image("sql.png", width=200)
    

st.markdown(
    """
    <div style="text-align: center">
        <h1>SQL QUERY GENERATOR</h1>
        <h3>I can generate SQL queries for you</h3>
        <h4>With explanations as well</h4>
        <p>This tool allows you to generate SQL queries based on your data</p>
    </div>
    """,
    unsafe_allow_html=True,
)

text_input = st.text_area("Enter your query here")
submit_button = st.button("Generate SQL query")

if submit_button and text_input.strip():
    with st.spinner("Generating SQL query..."):
        query_prompt = f"""
        Create an SQL query snippet using the below text:

        ....
        {text_input}
        ....

        I just want an SQL query
        """
        
        sql_query = clean_sql(generate(query_prompt))

        output_prompt = f"""
        What would be the expected response of this SQL query:

        ....
        {sql_query}
        ....

        Provide a sample tabular response with no explanation
        """
        expected_output = generate(output_prompt)

        explain_prompt = f"""
        Explain this SQL query:

        ....
        {sql_query}
        ....

        Please provide the simplest explanation
        """
        explanation = generate(explain_prompt)

    with st.container():
        st.success("SQL query generated successfully. Here is your SQL query:")
        st.code(sql_query, language="sql")

        st.success("Expected output of this query:")
        st.markdown(expected_output)

        st.success("Explanation of this query:")
        st.markdown(explanation)
elif submit_button:
    st.warning("Please enter a description first.")