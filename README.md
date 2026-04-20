# 🧮 Innovative Maths & Data Search Assistant

A powerful AI-powered assistant for mathematics solving, document search,
and data analysis — built with LangChain, Groq, ChromaDB, and Streamlit.

---

## ✨ Features

| Feature             | Description                                                                 |
| ------------------- | --------------------------------------------------------------------------- |
| 📄 Multi-Format RAG | Upload PDF, CSV, Excel, DOCX, TXT, JSON — ask questions in natural language |
| 🧮 Math Solver      | Solve equations, derivatives, integrals, matrices, statistics via SymPy     |
| 📊 Data Analyser    | Auto-profile datasets, run NL queries, generate interactive charts          |
| 💡 Auto Suggestions | Smart query suggestions based on documents, history, and context            |
| 💬 Chat Memory      | Conversational history with follow-up question support                      |
| 🔍 Semantic Search  | ChromaDB vector store with HuggingFace embeddings                           |
| 🌐 Web + Wikipedia  | Load content from URLs and Wikipedia directly                               |
| 📤 Export           | Export chat as TXT/JSON, export data as CSV                                 |

---

## 🛠️ Tech Stack

- **LLM:** Groq (llama3-70b-8192, mixtral-8x7b, gemma2)
- **Framework:** LangChain + LangChain Community
- **Vector DB:** ChromaDB (local persistent storage)
- **Embeddings:** HuggingFace `all-MiniLM-L6-v2`
- **Math Engine:** SymPy
- **Data Analysis:** Pandas + NumPy
- **Visualisation:** Plotly Express
- **UI:** Streamlit + Custom CSS

---

## 📁 Project Structure

maths-assistants/
├── app.py # Main Streamlit entry point
├── config/settings.py # Central configuration
├── rag/ # RAG pipeline (ingest, chunk, embed, retrieve, chain)
├── math_engine/ # SymPy-based math solver
├── data_engine/ # Pandas data analyser + Plotly visualiser
├── suggestions/ # Auto-suggestion engine
├── ui/ # Streamlit UI components
├── utils/ # Helpers, session management, export
├── assets/style.css # Custom dark theme CSS
├── vectordb/ # ChromaDB persistent storage
├── uploads/ # Temporary uploaded file storage
└── exports/ # Exported chat and data files

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
[git clone https://github.com/yourusername/maths-assistants.git](https://github.com/ASHUTOSH-KUMAR-RAO/Innvoative-maths-assistant.git)
cd maths-assistants
```

### 2. Create and Activate Conda Environment

```bash
conda create -n maths-assistant python=3.11 -y
conda activate maths-assistant
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get your free API key at: https://console.groq.com

### 5. Run the Application

```bash
streamlit run app.py
```

---

## 📦 Requirements

See `requirements.txt` for the full list. Key packages:

- `langchain`, `langchain-community`, `langchain-groq`
- `chromadb`, `sentence-transformers`
- `streamlit`, `streamlit-extras`
- `sympy`, `pandas`, `plotly`
- `pypdf`, `docx2txt`, `openpyxl`

---

## 💡 Usage Guide

### Chat Assistant Tab

1. Upload documents via the sidebar (PDF, CSV, DOCX, etc.)
2. Type your question or click a suggestion chip
3. The assistant retrieves relevant context and answers with source citations

### Maths Solver Tab

1. Select operation type (Equation, Derivative, Integral, etc.)
2. Enter your expression
3. Get step-by-step solutions with LaTeX rendering

### Data Analyser Tab

1. Upload a CSV or Excel file
2. View auto-generated dataset summary and statistics
3. Ask natural language queries about your data
4. Generate interactive charts (Bar, Line, Scatter, Pie, Heatmap, etc.)

---

## 🔑 Environment Variables

| Variable       | Required | Description                        |
| -------------- | -------- | ---------------------------------- |
| `GROQ_API_KEY` | ✅ Yes   | Groq API key from console.groq.com |

---

## 🧪 Running Tests

```bash
python -m pytest tests/ -v
```

---

## 🚀 Deployment

### Local

```bash
streamlit run app.py
```

### Streamlit Cloud

1. Push to GitHub
2. Go to share.streamlit.io
3. Connect your repo
4. Add `GROQ_API_KEY` in Secrets settings

---

## 📄 License

MIT License — free to use and modify.

---

## 🙏 Acknowledgements

- [LangChain](https://langchain.com)
- [Groq](https://groq.com)
- [ChromaDB](https://trychroma.com)
- [Streamlit](https://streamlit.io)
- [SymPy](https://sympy.org)
