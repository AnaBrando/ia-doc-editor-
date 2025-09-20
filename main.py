from graph import build_graph

def main():
    graph = build_graph()
    inputs = {"file_path": "meu_documento.docx"}
    result = graph.invoke(inputs)
    print("Arquivo editado salvo em:", result["output_file"])

if __name__ == "__main__":
    main()
