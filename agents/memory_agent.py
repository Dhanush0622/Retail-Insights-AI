memory_store = []

def add_memory(question, sql):
    memory_store.append({
        "question": question,
        "sql": sql
    })

def get_memory():

    if not memory_store:
        return "No prior context."

    context = "\n".join(
        [f"Q: {m['question']} | SQL: {m['sql']}" 
         for m in memory_store[-3:]]
    )

    return context
