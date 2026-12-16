
import streamlit as st

from langchain.agents import create_agent
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from tools import web_search, scrape_url


# ==========================================
# 1. LOAD API KEYS FROM STREAMLIT SECRETS
# ==========================================

try:
    mistral_api_key = st.secrets["MISTRALAI_API_KEY"]
    tavily_api_key = st.secrets["TAVILY_API_KEY"]

except KeyError as e:
    st.error(f"Missing API key in Streamlit Secrets: {e}")
    st.stop()


if not mistral_api_key or not tavily_api_key:
    st.error("One or more API keys are empty.")
    st.stop()


# Safe diagnostics (never print actual API keys)
print("MISTRAL KEY FOUND:", bool(mistral_api_key))
print("MISTRAL KEY LENGTH:", len(mistral_api_key))
print("MISTRAL KEY SUFFIX:", mistral_api_key[-4:])

print("TAVILY KEY FOUND:", bool(tavily_api_key))
print("TAVILY KEY LENGTH:", len(tavily_api_key))


# ==========================================
# 2. MISTRAL MODEL SETUP
# ==========================================

llm = ChatMistralAI(
    model="mistral-small-latest",
    temperature=0,
    api_key=mistral_api_key,
)


# ==========================================
# 3. SEARCH AGENT
# ==========================================

def build_search_agent():

    return create_agent(
        model=llm,
        tools=[web_search]
    )


# ==========================================
# 4. READER AGENT
# ==========================================

def build_reader_agent():

    return create_agent(
        model=llm,
        tools=[scrape_url]
    )


# ==========================================
# 5. WRITER CHAIN
# ==========================================

writer_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an expert research writer. Write clear, structured and insightful reports."
    ),
    (
        "human",
        """Write a detailed research report on the topic below.

Topic: {topic}

Research Gathered:
{research}

Structure the report as:
- Introduction
- Key Findings (minimum 3 well-explained points)
- Conclusion
- Sources (list all URLs found in the research)

Be detailed, factual and professional."""
    ),
])

writer_chain = writer_prompt | llm | StrOutputParser()


# ==========================================
# 6. CRITIC CHAIN
# ==========================================

critic_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a sharp and constructive research critic. Be honest and specific."
    ),
    (
        "human",
        """Review the research report below and evaluate it strictly.

Report:
{report}

Respond in this exact format:

Score: X/10

Strengths:
- ...
- ...

Areas to Improve:
- ...
- ...

One line verdict:
..."""
    ),
])

critic_chain = critic_prompt | llm | StrOutputParser()
