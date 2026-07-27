import re

def is_suspicious(url):
    suspicious_keywords = [
        "login", "verify", "secure", "update",
        "bank", "paypal", "account"
    ]

    if len(url) > 75:
        return True

    if re.search(r"\d+\.\d+\.\d+\.\d+", url):
        return True

    for keyword in suspicious_keywords:
        if keyword in url.lower():
            return True

    return False


url = input("Enter a URL: ")

if is_suspicious(url):
    print("⚠️ Suspicious URL detected!")
else:
    print("✅ URL appears safe.")
