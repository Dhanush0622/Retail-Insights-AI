from app.llm import fast_llm

def generate_insight(df):

    preview = df.head(20).to_string()

    prompt = f"""
You are a senior retail analyst.

Analyze the dataset and provide 
3–5 concise business insights.

DATA:
{preview}
"""

    return fast_llm(prompt)
