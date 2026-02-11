from agents.schema_agent import get_schema
from app.llm import fast_llm
from agents.memory_agent import get_memory

def generate_sql(question):

    schema = get_schema()
    memory = get_memory()

    prompt = f"""
You are an expert SQLite SQL generator.

STRICT RULES:
- Use ONLY table: sales
- Use ONLY columns listed below
- Never invent columns
- Use SQLite syntax
- Return ONLY SQL (no explanation)

Schema:
{schema}

Conversation Context:
{memory}

User Question:
{question}
"""

    sql = fast_llm(prompt)

    sql = (
        sql.replace("```sql", "")
        .replace("```", "")
        .strip()
    )

    return sql
