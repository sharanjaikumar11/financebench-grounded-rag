# FinanceBench Grounded RAG — Evaluation results and experiments

Sharan Jaikumar

The 50-question run checked whether the system found the right filing, retrieved a labelled page and cited the expected location. All 50 requests completed without provider errors.

### 1. Full evaluation   /   28 October 2026

| Measure | Result | What it means |
| --- | --- | --- |
| Filing recall | 50/50 (100%) | The expected filing appeared in retrieval. |
| Page recall | 47/49 (95.92%) | One question had no reference page. |
| Citation match | 36/50 (72%) | The citation matched the reference location. |
| Answers returned | 45/50 (90%) | The system abstained on five questions. |
| Supported answers | 42/50 (84%) | An automated review found source support. |

**Final answer accuracy is pending.** Five abstentions and one incorrect answer counted as unsuccessful. Two AES questions still need a decision on financial definitions. The automated review has not been independently verified by a human.

### 2. What changed with chunking?

The earlier experiment used the same 11 questions and three top-ranked chunks per strategy. Ten questions had page labels.

| Strategy | Page hits | Correct answers | Citation matches | Abstentions |
| --- | --- | --- | --- | --- |
| Fixed-token | 10/10 | 9/11 | 9/11 | 2/11 |
| Section-aware | 9/10 | 7/11 | 7/11 | 4/11 |

With fixed chunks, the final prompt retained the labelled page for 10/10 questions at K=3 and K=5, and 9/10 at K=10. Adding candidates can displace useful passages.

### 3. Where did the system fail?

| Example | Finding |
| --- | --- |
| AMD quick ratio | Including prepaid and other assets gave 1.77 instead of 1.57. |
| Verizon debt | The totals contradicted the stated direction of change. The system rejected the answer. |
| AES inventory turnover | Average and closing inventory produced different ratios. The question did not specify which to use. |

These are development results. The 50-case run used five top chunks and structured checks. Its scores cannot be compared directly with the earlier 11-case test.

*Sources    Saved generation and answer review runs 20261028_142603  /  15 October experiment report*
