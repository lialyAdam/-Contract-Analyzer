# 📄 AI-Powered Contract Analyzer

**AI-Powered Contract Analyzer** is a Streamlit web application that allows users to upload PDF contracts and get an automatic AI-powered analysis. The tool extracts **key clauses**, identifies **potential risks**, and highlights **unfair or non-compliant clauses** in contracts, helping users quickly understand important legal information.

---

## 🚀 Features

- Upload PDF contracts (up to 200MB).
- Extract **Key Clauses** automatically.
- Identify **Potential Risks**.
- Highlight **Unfair / Non-compliant Clauses**.
- Download analysis results as a **professional PDF**.
- User-friendly, modern dashboard-like interface.

---

## 🛠️ Tech Stack

- **Frontend / UI:** Streamlit
- **Backend / AI:** OpenAI GPT-4
- **PDF Processing:** pdfplumber
- **PDF Export:** ReportLab
- **Environment Management:** Python venv
- **Others:** dotenv for environment variables

---

## ⚡ Installation

1. Clone the repository:

```bash
git clone https://github.com/lialyAdam/-Contract-Analyzer.git
cd Contract-Analyzer
Create and activate a virtual environment:

bash
Copy code
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
Install dependencies:

bash
Copy code
pip install -r requirements.txt
Create a .env file and add your OpenAI API key:

env
Copy code
OPENAI_API_KEY=your_openai_api_key_here
Run the app:

bash
Copy code
streamlit run app.py
📁 Usage
Upload your PDF contract using the upload button.

Wait for the AI to analyze the contract.

View Key Clauses, Potential Risks, and Unfair Clauses.

Download the analysis as a PDF report.

⚠️ Notes
Only PDF files are supported.

Maximum file size: 200MB.

Ensure your OpenAI API key is valid.

👤 Author
Lial Adam

