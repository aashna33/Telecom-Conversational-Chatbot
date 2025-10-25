from selenium import webdriver
from bs4 import BeautifulSoup
import json

# Set up Selenium WebDriver
driver = webdriver.Chrome()
url = "https://www.airtel.in/airtel-thanks-app"
driver.get(url)

# Wait for the page to load
driver.implicitly_wait(10)

# Get the page source after JavaScript execution
soup = BeautifulSoup(driver.page_source, "html.parser")

faqs = []
# Find all accordion content sections
faq_containers = soup.find_all("div", class_="accordion-content")
for i, faq_container in enumerate(faq_containers, 1):
    print(f"\nFAQ Section {i}:")
    # Try to find the question (accordion toggle)
    question_tag = faq_container.find_previous("span", class_="accordion-toggle")
    if question_tag:
        question = question_tag.get_text(strip=True)
        print(f"Question found: {question}")
    else:
        print("Question tag not found!")
        # Try to find an alternative element for the question
        possible_question = faq_container.find_previous("button", class_="accordion-toggle")
        if possible_question:
            question = possible_question.get_text(strip=True)
            print(f"Alternative question found: {question}")
        else:
            print("No alternative question found!")
            continue
    
    # Find all <p> tags within the container for the answer
    p_tags = faq_container.find_all("p")
    answer = ""
    for p in p_tags:
        answer += p.get_text(strip=True) + " "
    
    if answer:
        print(f"Answer found: {answer.strip()}")
    else:
        print("Answer not found!")
    
    # Append the FAQ entry
    if question and answer:
        faqs.append({"question": question, "answer": answer.strip()})

# Print the FAQs
for i, faq in enumerate(faqs, 1):
    print(f"\nQ{i}: {faq['question']}")
    print(f"A{i}: {faq['answer']}")

# Save to JSON
with open("airtel_thanks.json", "w", encoding="utf-8") as f:
    json.dump(faqs, f, indent=2, ensure_ascii=False)

# Debugging info
faq_sections = soup.find_all("div", class_="accordion-content")
print(f"Number of FAQ sections found: {len(faq_sections)}")

# Close the browser
driver.quit()