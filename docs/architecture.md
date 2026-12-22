# FinanceBench Grounded RAG — Architecture and data flow

Sharan Jaikumar

The system prepares documents once. Each question then uses the saved index to find passages that Gemini can cite.

### 1. Build the index

```mermaid
flowchart TD
    N0["PDF, TXT or Markdown files"]
    N0 --> N1["Check for duplicates, extract text and normalize spacing"]
    N1 --> N2["Split into overlapping chunks and retain file names, page numbers and chunk IDs"]
    N2 --> N3["Create MiniLM vectors and store them with searchable text in SQLite and FTS5"]
```

### 2. Answer a question

```mermaid
flowchart TD
    N0["Streamlit or FastAPI sends the question to the shared query service"]
    N0 --> N1["Identify the company, year and quarter when available"]
    N1 --> N2["Search the index by meaning and by exact terms, then rank the results"]
    N2 --> N3["Select the highest-ranked chunks and add nearby text for context"]
    N3 --> N4["Send up to nine passages to Gemini with source IDs"]
    N4 --> N5["Check citations and, in evidence mode, verify quotes against the passages"]
```

| Evidence passes the checks | Evidence remains insufficient |
| --- | --- |
| Show the answer with filing and page references. | Return INSUFFICIENT_CONTEXT. Report provider errors separately. |

### 3. Evaluate the response

Compare retrieved files, pages, answers and citations with the reference dataset after generation. The reference answers and pages stay out of the query.

*Source    Project architecture and shared query service*
