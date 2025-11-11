# 🧠 Python Automation Tasks

This repository contains two small Python automation projects:

---

## 📊 Task 1 — Log Analysis

**File:** `task 1/analyze_logs.py`  
**Description:**  
Reads a CSV file of employee task logs and generates a time summary per user and per task type.

### 🧾 Input Files:
- `data.csv` / `task.csv` / `user.csv`

### ⚙️ Features:
- Reads and validates CSV data  
- Aggregates total task durations  
- Finds top 3 task types by total time  
- Handles invalid or missing data  
- Outputs a clean report

---

## 🌐 Task 2 — Web Scraping & AI Summarization

**File:** `task 2/scrape_summarize.py`  
**Description:**  
Fetches webpage content from a list of URLs, extracts titles and descriptions, summarizes them using the Gemini API, and saves results as CSV.

### 🧾 Input:
- `url.csv` → List of URLs

### 📤 Output:
- `result.csv` → Includes title, description, and AI-generated summary

### ⚙️ Libraries Used:
- `pandas`  
- `requests`  
- `beautifulsoup4`  
- `google-generativeai`

---

## 🚀 How to Run

### 1️⃣ Install dependencies
```bash
pip install pandas requests beautifulsoup4 google-generativeai


