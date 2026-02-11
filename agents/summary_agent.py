from agents.execution_agent import run_sql
from app.llm import fast_llm

def build_summary():

    q = "SELECT COUNT(*) as total_records FROM sales"

    df = run_sql(q)

    prompt = f"""
Create a short executive summary:

{df.to_string()}
"""

    return fast_llm(prompt)
