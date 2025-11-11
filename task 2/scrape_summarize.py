import os
import pandas as pd
import requests
from bs4 import BeautifulSoup
import google.generativeai as genai

# CONFIGURATION
API_KEY = "AIzaSyCVQZ9XHD0mHlZq7zC8at8ylAikxb90cqk"
INPUT_FILE = "task 2/url.csv"
OUTPUT_FILE = "task 2/result.csv"

# Hide warnings
os.environ["GRPC_VERBOSITY"] = "ERROR"
os.environ["GRPC_LOG_SEVERITY_LEVEL"] = "ERROR"

#  Gemini API
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-2.5-flash")

try:
    url_data = pd.read_csv(INPUT_FILE)
except FileNotFoundError:
    print("❌ Input file not found! Please check the file path and try again.")
    exit()

# STEP 2: SCRAPE WEBPAGE 
def get_page_info(url):
    """Fetch the title and meta description of a webpage."""
    try:
        response = requests.get(url, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")

        title = soup.title.string.strip() if soup.title else "No Title"
        meta_tag = soup.find("meta", attrs={"name": "description"})
        description = (
            meta_tag["content"].strip() if meta_tag and meta_tag.get("content") else "No Description"
        )

        return title, description

    except Exception as e:
        print(f"⚠️ Error while scraping {url}: {e}")
        return "Error", "Error"

# STEP 3: GENERATE AI 
def generate_summary(text):
    """Use Gemini AI to summarize webpage content in 2–3 lines."""
    try:
        prompt = f"Summarize this webpage in 2-3 lines:\n{text}"
        result = model.generate_content(prompt)
        return result.text.strip()
    except Exception as e:
        print("⚠️ Error while summarizing:", e)
        return "Summary not available"


# STEP 4: PROCESS 

results = []

for _, row in url_data.iterrows():
    url = row["url"]
    print(f"🔍 Processing: {url}")

    title, description = get_page_info(url)
    summary = generate_summary(description)

    results.append({
        "URL": url,
        "Title": title,
        "Description": description,
        "AI_Summary": summary
    })


output_df = pd.DataFrame(results)
output_df.to_csv(OUTPUT_FILE, index=False)

print(f"\n✅ All done! Results saved to '{OUTPUT_FILE}'.")
