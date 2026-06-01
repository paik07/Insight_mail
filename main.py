import os

print("Step 1: Scraping news...")
os.system("python3 scrapper.py")

print("Step 2: Filtering headlines...")
os.system("python3 classify.py")

print("Step 3: Generating summaries...")
os.system("python3 summarize.py")

print("Step 4: Creating HTML...")
os.system("python3 create_html.py")

print("Step 5: Sending email...")
os.system("python3 send_gmail.py")

print("Pipeline completed!")
