from langgraph.graph import StateGraph
from handlers.file_loader import load_word_file
from agents.editor_agent import edit_text
from handlers.file_writer import save_word_file

def build_graph():
    workflow = StateGraph(dict)

    workflow.add_node("load_file", load_word_file)
    workflow.add_node("edit_text", edit_text)
    workflow.add_node("save_file", save_word_file)

    workflow.set_entry_point("load_file")
    workflow.add_edge("load_file", "edit_text")
    workflow.add_edge("edit_text", "save_file")

    return workflow.compile()
