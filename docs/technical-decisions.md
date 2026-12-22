# FinanceBench Grounded RAG — Technical decisions

Sharan Jaikumar

The main design challenge was finding the correct financial figure with its reporting period, unit and source page. A match on the company name alone was insufficient.

### 1. Component choices

| Component | Reason for the choice | Trade-off |
| --- | --- | --- |
| Local MiniLM embeddings | Find related wording such as capital expenditure and purchases of equipment. | Similar wording can refer to different years or metrics. |
| SQLite and FTS5 | Store vectors, text and metadata locally. Keyword search helps with exact financial terms. | Large collections may need an indexed vector search service. |
| Financial ranking | Prioritize relevant statements and nearby rows before selecting passages. | Extra context can introduce competing figures. The cross-encoder was disabled. |
| Gemini with evidence checks | Link quotes to source IDs and check calculations and periods in the evaluated configuration. | A valid quote can still support the wrong interpretation. |

### 2. Why 200 tokens with 40-token overlap?

I tested five settings on ten filings. Page hits count how often the selected context included a reference page across ten labelled questions.

| Chunk size / overlap | Page hits | Chunks indexed | Mean context tokens |
| --- | --- | --- | --- |
| 100 / 40 | 8/10 | 13,740 | 900 |
| **200 / 40** | **10/10** | **5,154** | **1,800** |
| 300 / 40 | 10/10 | 3,176 | 2,700 |
| 200 / 0 | 8/10 | 4,126 | 1,800 |
| 200 / 80 | 10/10 | 6,868 | 1,800 |

The selected setting retained all ten pages with less text than 300/40 and fewer chunks than 200/80. Tokens here are whitespace-separated words. This test covered retrieval only.

### 3. Why retrieval for financial filings?

New filings can be indexed as they arrive, and readers can verify each figure in the PDF. Fine-tuning could help standardize response formats, but the system would still need current source documents.

*Sources    Technical decisions  /  Bounded chunk-size and overlap comparison*
