import requests
from bs4 import BeautifulSoup

# URL of the Airtel Broadband FAQ page
url = "https://www.airtel.in/broadband-faq"

# Send GET request to fetch the page content
response = requests.get(url)
if response.status_code != 200:
    print("Failed to retrieve the webpage")
    exit()

# Parse the HTML content
soup = BeautifulSoup(response.text, 'html.parser')

# Inspect the webpage structure:
# FAQs are usually in collapsible sections or question-answer blocks.
# On this page, questions appear in elements with a class containing 'accordion'

# Find all FAQ containers
faq_sections = soup.find_all('div', class_='accordion-item')

faqs = []

for section in faq_sections:
    # Extract question
    question_tag = section.find('button', class_='accordion-button')
    question = question_tag.get_text(strip=True) if question_tag else None

    # Extract answer (usually in a div inside the section)
    answer_tag = section.find('div', class_='accordion-collapse')
    answer = answer_tag.get_text(strip=True) if answer_tag else None

    if question and answer:
        faqs.append({'question': question, 'answer': answer})

# Print extracted FAQs
for i, faq in enumerate(faqs):
    print(f"Q{i+1}: {faq['question']}")
    print(f"A{i+1}: {faq['answer']}\n")

import json
with open("airtel_broadband_faqss.json", "w", encoding="utf-8") as f:
    json.dump(faqs, f, indent=2, ensure_ascii=False)