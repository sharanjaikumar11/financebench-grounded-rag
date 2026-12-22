# FinanceBench Grounded RAG — FinanceBench setup and usage

Sharan Jaikumar

The application answers questions about financial filings. It shows the filing and page numbers so a reader can check the answer against the original PDF.

### 1. Set up the project

Use Python 3.12 and Windows PowerShell. Open the repository folder and run the following commands. Create the virtual environment only once.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
```

### 2. Prepare the search index

Place the FinanceBench PDFs in **data/raw/financebench/pdfs**. The first command downloads the embedding model. The second builds the local index. Skip this step if both are already available.

```powershell
python -c "from sentence_transformers import SentenceTransformer as M; M('all-MiniLM-L6-v2')"
python scripts/index_documents.py data/raw/financebench/pdfs `
  --strategy fixed_token --chunk-size 200 --overlap 40 `
  --storage-directory data/processed/local_sentence_transformers
```

### 3. Start the demo

Enter the Gemini key when prompted. Keep this terminal open while using the app.

```powershell
$env:GEMINI_API_KEY = (Get-Credential -UserName Gemini `
  -Message 'Enter API key as password').GetNetworkCredential().Password
$env:ANSWER_PROVIDER = "gemini"
python -m streamlit run streamlit_app.py
```

Open **http://localhost:8501** or the local URL printed by Streamlit.

### 4. Add PDFs in Streamlit

1. In the sidebar, open **Add PDFs** and select **Choose PDFs**.
2. Select one or more text PDFs (up to 50 MB each), then click **Index uploaded PDFs**.
3. Check each file's status and chunk count before asking a question. A duplicate is already indexed.

Files persist in **data/raw/financebench/pdfs** and use the same local index as the original filings.
Anyone using this app instance can query them. Gemini may receive relevant passages when answering questions.
Only upload documents you are allowed to share. Unlock password-protected PDFs and run OCR on image-only scans first.

### 5. Check a response

**Question**   What was Best Buy's year-end FY2019 inventory balance in USD millions?

**Reference answer**   $5,409 million. Check the merchandise inventory row in the cited Best Buy filing. If evidence is insufficient, the app can return INSUFFICIENT_CONTEXT.

Run the unit tests with **python -m pytest tests/unit -q**.

[GitHub repository](https://github.com/sharanjaikumar11/financebench-grounded-rag)
