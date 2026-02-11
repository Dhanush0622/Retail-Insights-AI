def validate_result(df):

    if df is None:
        return "Query failed."

    if df.empty:
        return "Query executed but returned no rows."

    return "Query executed successfully."
