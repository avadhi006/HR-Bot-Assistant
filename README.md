# 🤖 Yours Truly HR Chatbot

Welcome to the **Yours Truly HR Chatbot** — an intelligent conversational assistant for all your HR-related queries! This project leverages advanced AI and vector search to provide instant, accurate answers from your HR knowledge base, all through a friendly Streamlit web UI.

---

## 🚀 Features

- ✅ Conversational memory for natural, flowing chats
- ✅ Real-time answers on HR topics
- ✅ Powered by FAISS, HuggingFace embeddings, and Google Gemini (via LangChain)
- ✅ Elegant, interactive UI with Streamlit
- ✅ Fast startup with locally stored embeddings

---

## 🧠 Tech Stack

| Component         | Description                                               |
|-------------------|----------------------------------------------------------|
| 🧠 LangChain      | Chains, memory, and retrieval logic                      |
| 🧩 FAISS          | Fast, local vector database for semantic search          |
| 🔍 HuggingFace    | Dense vector embeddings (sentence-transformers)          |
| 🌐 Google Gemini  | Conversational LLM (gemini-1.5-flash)                    |
| 🖼️ Streamlit      | Web UI framework                                         |
| 🧪 Dotenv         | Secure environment variable loading                      |

---

## 📁 Project Structure

```
├── app.py                # Main chatbot application
├── faiss_index/          # Directory containing FAISS vector index
├── demo.jpg              # Banner image for Streamlit UI
├── .env                  # Environment file storing API keys
└── README.md             # This file
```

---

## 📝 How It Works

1. **Embedding & Vector Store**
    - HR website data is embedded using `sentence-transformers/all-MiniLM-L6-v2`.
    - Embeddings are saved into a local FAISS index (`faiss_index/`).

2. **Query Handling**
    ```python
    def query(question, chat_history):
         # Loads FAISS index, uses Gemini LLM, retrieves relevant chunks,
         # maintains context, and returns conversational answers with sources.
    ```
3. **Chat UI via Streamlit**
    ```python
    def show_ui():
         # Displays chat messages, banner image, accepts user input,
         # calls query(), and updates conversation history.
    ```

---

## ⚙️ Environment Variables

Create a `.env` file with:
```ini
GOOGLE_GEMINI_API_KEY=your_google_api_key_here
```

---

## ✅ Installation & Run

```bash
# Clone the repository
git clone https://github.com/yourusername/hr-chatbot.git
cd hr-chatbot

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run hrpc-query.py
```

---

## 🧪 Requirements

Add a `requirements.txt` file with:
```
streamlit
langchain
langchain-google-genai
langchain-community
langchain-huggingface
sentence-transformers
faiss-cpu
python-dotenv
```

---
