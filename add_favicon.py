import glob

files = glob.glob("*.html")
favicon_tag = '\n    <link rel="icon" type="image/jpeg" href="profile picture.jpeg">\n'

for file in files:
    with open(file, "r", encoding="utf-8") as f:
        content = f.read()
    
    if "rel=\"icon\"" in content or "profile picture.jpeg" in content.split("</head>")[0]:
        continue # Already has a favicon
        
    # Insert before closing </head>
    if "</head>" in content:
        content = content.replace("</head>", f"{favicon_tag}</head>")
        with open(file, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Added favicon to {file}")
