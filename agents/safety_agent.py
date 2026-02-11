def is_safe_sql(sql: str):

    forbidden = ["drop", "delete", "update", "insert", "alter"]

    sql_lower = sql.lower()

    if any(word in sql_lower for word in forbidden):
        return False

    if "from sales" not in sql_lower:
        return False

    return True
