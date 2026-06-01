import time
import google.generativeai as genai

genai.configure(api_key="API_KEY")

model = genai.GenerativeModel("gemini-2.5-flash")

with open("filtered_headlines.txt", "r", encoding="utf-8") as file:
    headlines = file.readlines()

with open("digest.txt", "w", encoding="utf-8") as output_file:

    for headline in headlines:

        headline = headline.strip()

        if not headline:
            continue

        prompt = f"""
Write a concise 2-sentence news summary.

Headline:
{headline}
"""

        try:
            response = model.generate_content(prompt)

            summary = response.text.strip()

            output_file.write(
                f"HEADLINE: {headline}\n"
            )

            output_file.write(
                f"SUMMARY: {summary}\n"
            )

            output_file.write(
                "-" * 60 + "\n"
            )

            print(f"Processed: {headline}")

            time.sleep(2)

        except Exception as e:
            print(f"Error processing: {headline}")
            print(e)

print("digest.txt created successfully")
