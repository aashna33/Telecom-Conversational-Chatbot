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
for faq_container in faq_containers:
    # Try to find the question in a broader range of elements
    question_tag = None
    # Try <button> with class="accordion-toggle"
    question_tag = faq_container.find_previous("button", class_="accordion-toggle")
    if not question_tag:
        # Try <span> with class="accordion-toggle"
        question_tag = faq_container.find_previous("span", class_="accordion-toggle")
    if not question_tag:
        # Try an <h2> or <h3> tag (common for FAQ headers)
        question_tag = faq_container.find_previous(["h2", "h3"])
    if not question_tag:
        # Try a <div> with class containing "accordion"
        question_tag = faq_container.find_previous("div", class_=lambda x: x and "accordion" in x)

    if question_tag:
        question = question_tag.get_text(strip=True)
    else:
        print("Question not found for this section, skipping...")
        continue
    
    # Extract all text within the faq_container as the answer
    answer = faq_container.get_text(separator=" ", strip=True)
    # Clean up the answer by replacing multiple spaces and handling newlines
    answer = " ".join(answer.split())
    
    # Append the FAQ entry
    if question and answer:
        faqs.append({"question": question, "answer": answer})

# Print the FAQs
for i, faq in enumerate(faqs, 1):
    print(f"\nQ{i}: {faq['question']}")
    print(f"A{i}: {faq['answer']}")

# Save to JSON
with open("airtel_thankss.json", "w", encoding="utf-8") as f:
    json.dump(faqs, f, indent=2, ensure_ascii=False)

# Debugging info
faq_sections = soup.find_all("div", class_="accordion-content")
print(f"Number of FAQ sections found: {len(faq_sections)}")

# Close the browser
driver.quit()