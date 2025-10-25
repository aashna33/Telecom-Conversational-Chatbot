import requests
from bs4 import BeautifulSoup

url = "https://www.airtel.in/broadband-faq"
headers = {
    "User-agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

soup = BeautifulSoup(response.text, "html.parser")

faqs = []
# Find the div containing the FAQs
faq_container = soup.find("div", class_="col-sm-12")
if faq_container:
    # Find all <p> tags within the container
    p_tags = faq_container.find_all("p")
    current_question = None
    
    for p in p_tags:
        # Check if the <p> tag contains a <strong> tag (indicating a question)
        strong_tag = p.find("strong")
        if strong_tag:
            # If we have a previous question, save the FAQ pair
            if current_question:
                faqs.append({"question": current_question, "answer": current_answer})
            current_question = strong_tag.get_text(strip=True)
            current_answer = ""
        else:
            # If no <strong> tag, this is part of the answer
            if current_question:
                current_answer += p.get_text(strip=True) + " "

    # Append the last FAQ pair
    if current_question and current_answer:
        faqs.append({"question": current_question, "answer": current_answer.strip()})

# Print the FAQs
for i, faq in enumerate(faqs, 1):
    print(f"\nQ{i}: {faq['question']}")
    print(f"A{i}: {faq['answer']}")

# Save to JSON
import json
with open("airtel_broadband.json", "w", encoding="utf-8") as f:
    json.dump(faqs, f, indent=2, ensure_ascii=False)

# Debugging info
print("Status code:", response.status_code)
faq_sections = soup.find_all("div", class_="col-sm-12")
print(f"Number of FAQ sections found: {len(faq_sections)}")