from docx import Document

def load_word_file(state: dict) -> dict:
    doc = Document(state["file_path"])
    text = "\n".join([p.text for p in doc.paragraphs])
    state["original_text"] = text
    return state
