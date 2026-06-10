import glob

files = glob.glob("*.html")

evorise_credit = '<div class="credits">Developed and Design by: <a href="https://www.facebook.com/EvoRiseSolutions/" target="_blank" class="text-primary font-weight-bold">EvoRise Solution</a></div>'

for file in files:
    with open(file, "r", encoding="utf-8") as f:
        content = f.read()
    
    if "EvoRise Solution" in content:
        continue

    # Try to find the exact old credits div
    old_credit = '<div class="credits">\n                    ডেভেলপমেন্ট ও ডিজাইন: <a href="#" class="text-primary font-weight-bold">Antigravity AI</a>\n                </div>'
    if old_credit in content:
        content = content.replace(old_credit, evorise_credit)
    else:
        # If the credit div is missing, find the copyright div and append it after
        copyright_div = '<div class="copyright">&copy; <span id="currentYear">2026</span> <strong>ডিজিটাল নেটওয়ার্ক</strong>। সর্বস্বত্ব সংরক্ষিত।</div>'
        if copyright_div in content:
            content = content.replace(copyright_div, copyright_div + evorise_credit)
        else:
            # Handle index.html formatted differently
            copyright_div_index = '<div class="copyright">\n                    &copy; <span id="currentYear">2026</span> <strong>ডিজিটাল নেটওয়ার্ক</strong>। সর্বস্বত্ব সংরক্ষিত。\n                </div>'
            old_credit_index = '<div class="credits">\n                    ডেভেলপমেন্ট ও ডিজাইন: <a href="#" class="text-primary font-weight-bold">Antigravity AI</a>\n                </div>'
            if old_credit_index in content:
                content = content.replace(old_credit_index, evorise_credit)

    with open(file, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Updated {file}")
