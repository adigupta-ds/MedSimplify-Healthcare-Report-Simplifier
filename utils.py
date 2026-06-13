from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate

def get_llm():
    return Ollama(model="gemma2:2b")

def simplify_report(text):
    llm = get_llm()

    prompt = PromptTemplate.from_template("""
You are a medical expert.

Your task is to analyze the medical report given below and produce the output.

IMPORTANT:
- Do NOT ask for the report again
- Do NOT say "please provide report"
- ONLY analyze the given report
- Always give the final answer

Medical Report:
{report}

Output format:

Simple Explanation:
(Explain in very easy language)

Key Findings:
- point 1
- point 2
- point 3

Precautions:
- point 1
- point 2
""")

    chain = prompt | llm

    response = chain.invoke({"report": text})

    return response