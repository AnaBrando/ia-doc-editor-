from openai import OpenAI

client = OpenAI()

def edit_text(state: dict) -> dict:
    prompt = f"""
    Revise o texto abaixo corrigindo gramática, ortografia e melhorando o estilo.
    Mantenha a mesma estrutura de parágrafos.

    Texto:
    {state['original_text']}
    """
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":prompt}]
    )
    state["edited_text"] = response.choices[0].message.content
    return state
