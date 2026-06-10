import re
import os

files_to_process = ["about.html", "packages.html", "coverage.html", "speed-test.html", "shop.html"]

def process_html(filepath):
    if not os.path.exists(filepath):
        return
        
    with open(filepath, "r", encoding="utf-8") as f:
        html = f.read()

    # Replacements
    html = html.replace("Sonic Network", "Digital Network")
    html = html.replace("সনিক নেটওয়ার্ক", "ডিজিটাল নেটওয়ার্ক")
    html = html.replace("sonicnetwork.info/wp-content/uploads/sonic-logo.png", "profile picture.jpeg")
    html = html.replace("https://sonicnetwork.info/wp-content/uploads/sonic-logo-300x142.png", "profile picture.jpeg")
    html = html.replace("https://sonicnetwork.info/wp-content/uploads/sonic-logo-150x71.png", "profile picture.jpeg")
    html = html.replace("https://sonicnetwork.info/wp-content/uploads/sonic-logo-768x363.png", "profile picture.jpeg")
    html = html.replace("https://web.facebook.com/profile.php?id=100084881310104", "https://www.facebook.com/profile.php?id=61564795840906")
    html = html.replace("১নং চরলক্ষ্যা ইউনিয়ন মার্কেট, কর্ণফূলী থানার পিছনে, চরলক্ষ্যা, বোর্ড-বাজার", "অফিস: বণিক লাইন, মসজিদ রোড, খাগড়াছড়ি সদর , খাগড়াছড়ি।")
    html = html.replace("চট্টগ্রাম", "খাগড়াছড়ি")
    html = html.replace("কর্ণফূলী", "খাগড়াছড়ি")
    html = html.replace("কর্ণফুলী", "খাগড়াছড়ি")
    html = html.replace("মইজ্যারটেক", "খাগড়াছড়ি সদর")
    html = html.replace("খুইদ্যারটেক", "মহালছড়ি")
    html = html.replace("সৈন্যারটেক", "দীঘিনালা")
    html = html.replace("পুরাতন ব্রীজঘাট", "মাটিরাঙ্গা")
    html = html.replace("আয়ুব বিবি কলেজ রোড", "পানছড়ি")

    # Menu replace 'media-server' with 'shop' visually
    html = html.replace("মিডিয়া সার্ভার", "শপ")

    # Phone replacements
    html = html.replace("০১৭৮২৬২২৩৮৬", "01871583061")
    html = html.replace("01782622386", "01871583061")

    html = html.replace("০১৭৮৭৯৮১১৮৫ ( আসাদুল )", "01871583061 (সাপোর্ট)")
    html = html.replace("০১৩১৬৮৩৯২৮৮ ( জিসান )", "+8801993418496 (সাপোর্ট)")
    html = html.replace("০১৯৯৭৭৯৬১১৯ ( সাকিব )", "01993-418496 (WhatsApp)")
    html = html.replace("০১৭৮২৬২২৩৮৬ ( অফিস )", "01871583061 (অফিস)")
    html = html.replace("01787981185", "01871583061")
    html = html.replace("01316839288", "01993418496")
    html = html.replace("01997796119", "01993418496")
    
    # Packages replace inside packages.html
    html = html.replace("১৫ এম্বিপিএস", "01 - STARTER")
    html = html.replace("৬০০  টাকা", "৬০০ টাকা")

    html = html.replace("২০  এম্বিপিএস", "02 - VALUE PLUS")
    html = html.replace("৭০০  টাকা", "৭০০ টাকা")

    html = html.replace("২৫   এম্বিপিএস", "03 - STANDARD")
    html = html.replace("৮০০  টাকা", "৮০০ টাকা")
    
    # Fix menu active states if any depending on file.
    
    # Links pointing back to sonicnetwork.info should be replaced to local .html
    # Be careful here.
    html = html.replace('href="https://sonicnetwork.info/"', 'href="index.html"')
    html = html.replace('href="https://sonicnetwork.info/about-us/"', 'href="about.html"')
    html = html.replace('href="https://sonicnetwork.info/packages/"', 'href="packages.html"')
    html = html.replace('href="https://sonicnetwork.info/coverage/"', 'href="coverage.html"')
    html = html.replace('href="https://sonicnetwork.info/speed-test/"', 'href="speed-test.html"')
    html = html.replace('href="https://sonicnetwork.info/media-server/"', 'href="shop.html"')
    html = html.replace('href="https://sonicnetwork.info/contact-us/"', 'href="#contact"') # or make contact.html
    
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(html)

for f in files_to_process:
    process_html(f)
    
# also update index.html links
process_html("index.html")
