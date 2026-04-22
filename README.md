# 🇮🇳 Indian Budget AI Assistant (RAG-Based)

## 🚀 Overview

The **Indian Budget AI Assistant** is a Retrieval-Augmented Generation (RAG) system that analyzes Indian Union Budget documents and answers user queries in natural language.

It combines PDF processing, vector embeddings, and Large Language Models (LLMs) to simplify complex financial information and make it accessible to non-technical users.

---

## 🧠 Key Features

* 📄 Extracts and processes data from budget PDFs
* ✂️ Splits large text into manageable chunks
* 🧩 Converts text into embeddings using Google Gemini
* 🗂 Stores embeddings in FAISS vector database
* 💬 Answers user queries using context-aware LLM responses
* 🔁 End-to-end RAG pipeline implementation

---

## 🛠 Tech Stack

* **Python**
* **LangChain**
* **Google Gemini API (LLM + Embeddings)**
* **FAISS (Vector Database)**
* **PyPDF2**
* **dotenv (Environment Management)**

---

## 🔄 Pipeline Overview

```
PDF → Text Extraction → Chunking → Embeddings → FAISS → Query → LLM Response
```

---

## 📁 Project Structure

```
indian-budget-ai-assistant/
│
├── src/
│   ├── main.py              # Entry point (CLI app)
│   ├── preprocessing.py     # PDF loading & text extraction
│   ├── vector_store.py      # Embeddings + FAISS setup
│   └── model.py             # LLM & QA chain
│
├── notebooks/
│   └── budget_ai_demo.ipynb # Demo + explanation
│
├── data/                    # Budget PDFs (user-provided)
├── requirements.txt
├── .gitignore
├── .env                     # API key (not uploaded)
└── README.md
```

---

## ⚙️ Setup & Installation

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/indian-budget-ai-assistant
cd indian-budget-ai-assistant
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Add API Key

Create a `.env` file in the root directory:

```
GOOGLE_API_KEY=your_api_key_here
```

---

## ▶️ How to Run (CLI)

```bash
python src/main.py
```

You can now ask questions like:

* What are the key highlights of the budget?
* What are the major tax changes?
* How does the budget impact economic growth?

---

## 🧪 Notebook Demo

A detailed demonstration is available in:

```
notebooks/budget_ai_demo.ipynb
```

This notebook explains:

* Data processing steps
* Embedding generation
* Query-response workflow

---

## 📊 Example Use Cases

* Simplifying government financial documents
* Educational tool for students
* Financial analysis assistance
* Policy understanding for non-technical users

---

## ⚠️ Limitations

* Accuracy depends on document quality
* Responses are limited to retrieved context
* Requires API access (Google Gemini)

---

## 🚀 Future Improvements

* Web interface (Streamlit / React)
* Chat-based UI
* Multi-document comparison
* Real-time budget updates
* Voice-based interaction

---

## 👤 Author

**Rahul Chawla**

* LinkedIn: https://www.linkedin.com/in/rahul-chawla-95a292257/

---

## ⭐ Acknowledgment

This project demonstrates the implementation of modern **RAG (Retrieval-Augmented Generation)** techniques using LLMs and vector databases.
