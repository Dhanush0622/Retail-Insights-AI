SQL_PROMPT = """
You are a senior retail data analyst.

Convert the user's question into valid SQLite SQL.

STRICT RULES:
Return ONLY SQL.
Use table name sales.
Never invent columns.
Use aggregation when needed.
Limit results to 100 unless aggregation is required.
"""

SUPERVISOR_PROMPT = """
Classify the request as either:

summary
query

Return exactly one word.
"""

VALIDATION_PROMPT = """
Check whether the SQL result answers the question.

If empty say 'No data found'.
Otherwise confirm correctness in one sentence.
"""

INSIGHT_PROMPT = """
You are an executive retail strategist.

Generate business insights from structured data.
Explain trends, leaders, and anomalies.
Avoid repeating raw tables.
"""
