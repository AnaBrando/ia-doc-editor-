from docx import Document

def save_word_file(state: dict) -> dict:
    new_doc = Document()
    for paragraph in state["edited_text"].split("\n"):
        new_doc.add_paragraph(paragraph)
    output_path = "documento_editado.docx"
    new_doc.save(output_path)
    state["output_file"] = output_path
    return state
