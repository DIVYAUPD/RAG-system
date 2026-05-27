def build_prompt(context, query):

    prompt = f"""
Answer the question using only the provided context.

Context:
{context}

Question:
{query}
"""

    return prompt
