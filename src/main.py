import os
from dotenv import load_dotenv
from preprocessing import load_pdfs
from vector_store import create_vector_store
from model import load_model

load_dotenv()

def main():
    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        print("❌ Please set GOOGLE_API_KEY in .env file")
        return

    os.environ["GOOGLE_API_KEY"] = api_key

    print("📄 Loading PDFs...")

    files = [
        "data/Budget_Speech.pdf",
        "data/financial_statement.pdf"
    ]

    text = load_pdfs(files)

    print("🧠 Creating vector store...")
    vector_store = create_vector_store(text)

    print("🤖 Loading model...")
    chain = load_model()

    print("\n✅ Ready! Ask your questions.\n")

    while True:
        query = input("👉 ")

        if query.lower() == "exit":
            break

        docs = vector_store.similarity_search(query)

        response = chain(
            {
                "input_documents": docs,
                "question": query
            },
            return_only_outputs=True
        )

        print("\n💡 Answer:\n", response["output_text"], "\n")


if __name__ == "__main__":
    main()