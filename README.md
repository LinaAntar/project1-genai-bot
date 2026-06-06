# Project 1: Rule-Based AI Chatbot (Deterministic Logic Skeleton)

## Overview
This project serves as the foundation phase of my Artificial Intelligence Engineering internship at **DecodeLabs**. It implements a structured, deterministic "White Box" rule-based AI chatbot focusing on clean control flow, sanitization pipelines, and algorithmic efficiency.

By choosing a dictionary-based architecture over an unstable `if-elif` ladder, the system ensures $O(1)$ constant time complexity lookup regardless of the rule-base scale, providing total traceability with zero hallucination risk.

---

## Architecture Blueprint (IPO Model)
The application adheres strictly to the **Input-Process-Output** data flow model:

1. **INPUT (Raw Feed):** Captures continuous user prompts within an infinite runtime cycle.
2. **PROCESS (The Logic Skeleton):** * **Sanitization & Normalization:** Converts strings to lowercase, trims empty whitespace, and dynamically filters out trailing punctuation characters (`?`, `!`, `.`) to protect matching intent.
   * **Intent Matching:** Leverages an atomic `.get()` method for constant-time hash map dictionary lookups paired with a fallback mechanism.
3. **OUTPUT (Feedback Loop):** Delivers instantaneous deterministic text strings back to the user loop or gracefully triggers a clean programmatic termination on exit keywords.

---

## Project Structure
As shown in the file workspace layout:
* `main.py` - The continuous `while` execution loop layer and exit strategy router.
* `processor.py` - The data sanitization engine and atomic dictionary `.get()` fallback processor.
* `knowledge.py` - The deterministic repository containing pre-defined intent keys and corresponding responses.

---

## Features Implemented
- [x] **Continuous Input Loop:** Keeps the execution state active until a kill command is received.
- [x] **Advanced Input Sanitization:** Gracefully normalizes case variations and strips interrupting symbols (e.g., matching `"HELP!!"` or `"how are you?"` cleanly).
- [x] **$O(1)$ Complexity Mapping:** Utilizes key-value pairing instead of performance-degrading linear scan conditional ladders.
- [x] **Safe Fallback Engine:** Handles unrecognized user inputs dynamically without crashing.
- [x] **Clean Exit Strategies:** Recognizes termination keywords to securely exit the runtime environment.

---

## How to Run
Ensure you have Python installed, then execute the main pipeline script from your root directory:

```bash
python main.py