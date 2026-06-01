html = """
<html>
<body style="font-family: Arial; max-width: 800px; margin: auto;">
<h1 style="color: blue;">AI News Digest</h1>
<p>Latest AI & Technology News</p>
<hr>
"""

with open("digest.txt", "r", encoding="utf-8") as file:
    html += "<pre>"
    html += file.read()
    html += "</pre>"

html += """
</body>
</html>
"""

with open("digest.html", "w", encoding="utf-8") as file:
    file.write(html)

print("HTML created")
