# Name: Ayush Singh
# ERP / Roll No: 10356
# Section: J
# Unit: 1
# Question: 1.2

import re

paragraph = input("Enter a paragraph: ")
password = input("Enter a candidate password: ")

words = re.findall(r"\b\w+\b", paragraph)
sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]
palindromes = [w for w in words if w.lower() == w[::-1].lower()]

def mask_email(match):
    username, domain = match.group().split("@", 1)
    return username[:1] + "*" * max(1, len(username) - 1) + "@" + domain

masked = re.sub(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", mask_email, paragraph)
masked = re.sub(r"\b\d{10,15}\b", lambda m: "*" * (len(m.group()) - 4) + m.group()[-4:], masked)

print("\nText Report")
print("Words:", len(words))
print("Sentences:", len(sentences))
print("Uppercase:", sum(c.isupper() for c in paragraph))
print("Lowercase:", sum(c.islower() for c in paragraph))
print("Digits:", sum(c.isdigit() for c in paragraph))
print("Special symbols:", sum(not c.isalnum() and not c.isspace() for c in paragraph))
print("Spaces:", sum(c.isspace() for c in paragraph))
print("Palindrome words:", ", ".join(palindromes) or "None")
print("Reversed words:", " ".join(w[::-1] for w in words))
print("Masked preview:", masked)

rules = {
    "At least 10 characters": len(password) >= 10,
    "Mixed case": any(c.isupper() for c in password) and any(c.islower() for c in password),
    "Contains a digit": any(c.isdigit() for c in password),
    "Contains a symbol": any(not c.isalnum() and not c.isspace() for c in password),
    "No spaces": not any(c.isspace() for c in password)
}

print("\nPassword Audit")
for rule, passed in rules.items():
    print(rule, ":", "Pass" if passed else "Fail")
print("Strength score:", sum(rules.values()), "/ 5")
