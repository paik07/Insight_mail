import google.generativeai as genai

genai.configure(api_key="API_KEY")

model = genai.GenerativeModel("gemini-2.5-flash")

with open("headlines.txt", "r", encoding="utf-8") as file:
    headlines = [
        h.strip()
        for h in file.readlines()
        if h.strip() and h.strip() not in ["Topics", "More from TechCrunch"]
    ]

prompt = f"""
From the list below, return ONLY the headlines related to
AI, Technology, Software, Programming, Data Science,
Cybersecurity, Cloud, or Startups.

One headline per line.

Headlines:
{chr(10).join(headlines)}
"""

response = model.generate_content(prompt)

with open("filtered_headlines.txt", "w", encoding="utf-8") as file:
    file.write(response.text)

print("Filtered headlines saved.")
