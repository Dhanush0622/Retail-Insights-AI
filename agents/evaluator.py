def evaluate_response(sql, df, insight):
    evaluation = {
        "sql_valid": True,
        "data_returned": True,
        "insight_quality": "good",
        "remarks": []
    }

    if not sql or "select" not in sql.lower():
        evaluation["sql_valid"] = False
        evaluation["remarks"].append("SQL generation failed.")

    if df is None or df.empty:
        evaluation["data_returned"] = False
        evaluation["remarks"].append("Query returned no data.")

    if insight is None or len(insight.strip()) < 20:
        evaluation["insight_quality"] = "poor"
        evaluation["remarks"].append("Insight is too shallow.")

    if not evaluation["remarks"]:
        evaluation["remarks"].append("Response looks good.")

    return evaluation
