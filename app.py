import os
from io import BytesIO
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import pdfplumber
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

# ----------------------------
# Load OpenAI API key
# ----------------------------
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

# ----------------------------
# Function to analyze contract
# ----------------------------
def analyze_contract(text):
    prompt = f"""
    Read this contract and identify the following:
    1. Key clauses
    2. Potential risks
    3. Unfair or non-compliant clauses

    Contract: {text}
    """
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

# ----------------------------
# Function to safely extract sections
# ----------------------------
def safe_extract(text, start_keyword, end_keyword=None):
    start_index = text.lower().find(start_keyword.lower())
    if start_index == -1:
        return "Could not extract this section."
    start_index += len(start_keyword)
    if end_keyword:
        end_index = text.lower().find(end_keyword.lower(), start_index)
        if end_index == -1:
            return text[start_index:].strip()
        return text[start_index:end_index].strip()
    return text[start_index:].strip()

# ----------------------------
# Function to export PDF (Unicode safe)
# ----------------------------
def export_pdf(text):
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter)
    styles = getSampleStyleSheet()
    # Custom styles
    styles.add(ParagraphStyle(name='SectionTitle', fontSize=16, leading=20, spaceAfter=10, textColor=colors.darkblue))
    styles.add(ParagraphStyle(name='Content', fontSize=12, leading=15))

    elements = []
    # Split the AI result into lines
    for line in text.split('\n'):
        elements.append(Paragraph(line.replace('\u2019', "'"), styles['Content']))
        elements.append(Spacer(1,5))

    doc.build(elements)
    buffer.seek(0)
    return buffer

# ----------------------------
# Streamlit UI
# ----------------------------
st.set_page_config(page_title="AI-Powered Contract Analyzer", layout="wide")

# Header
st.markdown("""
<div style="background-color:#4a90e2;padding:25px;border-radius:10px">
    <h1 style="color:white;text-align:center;">📄 AI-Powered Contract Analyzer</h1>
    <p style="color:white;text-align:center;font-size:16px;">
        Upload your PDF contract and get an automatic AI-powered analysis instantly.
    </p>
</div>
""", unsafe_allow_html=True)

# File uploader card
st.markdown("""
<div style="background-color:#f0f4f8;padding:15px;border-radius:10px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);margin-top:10px;">
    <p style="font-weight:bold;">Upload your contract (PDF)</p>
</div>
""", unsafe_allow_html=True)

uploaded_file = st.file_uploader("", type=["pdf"])

if uploaded_file:
    with pdfplumber.open(uploaded_file) as pdf:
        text = ""
        for page in pdf.pages:
            text += page.extract_text() + "\n"

    with st.spinner("Analyzing contract with AI..."):
        analysis_result = analyze_contract(text)

    # Extract sections safely
    key_clauses = safe_extract(analysis_result, "Key clauses:", "Potential risks:")
    potential_risks = safe_extract(analysis_result, "Potential risks:", "Unfair or non-compliant clauses:")
    unfair_clauses = safe_extract(analysis_result, "Unfair or non-compliant clauses:")

    # Display sections with colored cards
    st.markdown(f"""
    <div style="background-color:#dff0d8;padding:15px;border-radius:10px;margin-top:10px;">
        <h3 style="color:#3c763d;">📝 Key Clauses</h3>
        <p style="color:#3c763d;">{key_clauses}</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div style="background-color:#fcf8e3;padding:15px;border-radius:10px;margin-top:10px;">
        <h3 style="color:#8a6d3b;">⚠️ Potential Risks</h3>
        <p style="color:#8a6d3b;">{potential_risks}</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div style="background-color:#f2dede;padding:15px;border-radius:10px;margin-top:10px;">
        <h3 style="color:#a94442;">🚨 Unfair / Non-compliant Clauses</h3>
        <p style="color:#a94442;">{unfair_clauses}</p>
    </div>
    """, unsafe_allow_html=True)

    # Download button
    st.download_button(
        label="💾 Download Analysis as PDF",
        data=export_pdf(analysis_result),
        file_name="contract_analysis.pdf",
        mime="application/pdf",
        key="download-btn"
    )

# Sidebar tips
st.sidebar.header("Tips")
st.sidebar.info("""
- Upload a single PDF contract at a time.
- Maximum file size: 200MB.
- Wait a few seconds for the AI to analyze the contract.
""")
