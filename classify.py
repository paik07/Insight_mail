import time
import google.generativeai as genai

genai.configure(api_key="API_KEY")

model = genai.GenerativeModel("gemini-2.5-flash")

with open("headlines.txt", "r", encoding="utf-8") as file:
    headlines = file.readlines()

valid_headlines = []

for headline in headlines:
    headline = headline.strip()

    if not headline:
        continue

    if headline in ["Topics", "More from TechCrunch"]:
        continue

    prompt = f"""
Answer with only YES or NO.

Is this headline related to AI, Technology, Software,
Programming, Startups, Data Science, or Machine Learning?

Headline: {headline}
"""

    try:
        response = model.generate_content(prompt)

        answer = response.text.strip().upper()

        print(f"{headline} -> {answer}")

        if "YES" in answer:
            valid_headlines.append(headline)

        time.sleep(2)

    except Exception as e:
        print(f"Error processing headline: {headline}")
        print(e)
        continue

with open("filtered_headlines.txt", "w", encoding="utf-8") as file:
    for headline in valid_headlines:
        file.write(headline + "\n")

print(f"\nSaved {len(valid_headlines)} headlines.")
