from agents.supervisor import supervisor
from agents.summary_agent import build_summary
from agents.evaluator import evaluate_response

def pipeline(query):

    sql, df, validation, insight = supervisor(query)

    summary = build_summary()

    evaluation = evaluate_response(sql, df, insight)

    return sql, df, validation, insight, summary, evaluation
