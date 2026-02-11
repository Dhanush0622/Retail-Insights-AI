from agents.sql_agent import generate_sql
from agents.execution_agent import run_sql
from agents.validation_agent import validate_result
from agents.insight_agent import generate_insight
from agents.safety_agent import is_safe_sql
from agents.memory_agent import add_memory


def supervisor(query):

    sql = generate_sql(query)

    if not is_safe_sql(sql):
        raise Exception("Unsafe SQL detected.")

    try:
        df = run_sql(sql)
    except Exception as e:
        raise Exception(f"SQL Execution Failed: {e}")

    validation = validate_result(df)

    insight = generate_insight(df)

    add_memory(query, sql)

    return sql, df, validation, insight
