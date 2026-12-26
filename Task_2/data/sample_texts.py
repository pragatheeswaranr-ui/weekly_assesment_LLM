
# Sample texts for LLM capability and limitation testing

summarisation_text = """
ABC Technologies is a software company based in Chennai.
The company provides web development, cloud services and
technical support to business customers.

Recently, the company received several customer complaints
about delayed support responses. Some customers reported
that their login issues were not resolved quickly.

The management decided to introduce an AI-based customer
support system to improve response time and customer
satisfaction. The system should classify tickets, identify
important information and provide helpful responses.

The company will first test the AI system with a small
group of customers before launching it publicly.
"""

classification_text = """
Customer Ticket:
I purchased a laptop two days ago. The laptop is not
starting even after charging. I would like a replacement
or refund.
"""

extraction_text = """
Customer Name: Arun Kumar
Email: arun@example.com
Order ID: ORD-2026-1045
Product: Laptop
Purchase Date: 20 December 2026
Issue: Laptop is not powering on.
Requested Action: Replacement
"""

translation_text = """
Thank you for contacting our customer support team.
We have received your complaint and our technical team
will investigate the issue. We will update you soon.
"""

code_generation_text = """
Write a Python function named calculate_discount(price, percentage).

Requirements:
1. Accept product price and discount percentage.
2. Calculate the discount amount.
3. Return the final price after discount.
4. Return 0 if the price is negative.
5. Do not allow a discount percentage below 0 or above 100.
"""

arithmetic_problem = """
A company purchases 25 laptops at Rs. 40,000 each.
The supplier provides a 10% discount on the total purchase.
The company then pays 18% GST on the discounted amount.

Calculate:
1. Original total amount.
2. Discount amount.
3. Amount after discount.
4. GST amount.
5. Final amount paid.
"""

logic_puzzle = """
A company has three employees: Arun, Bala and Charan.

One is a developer, one is a tester and one is a manager.

Clues:
1. Arun is not the manager.
2. Bala is not the developer.
3. Charan is the tester.

Identify each employee's role.
"""

# Context test: the important fact is deliberately in the middle.

context_test_text = """
ABC Technologies started its operations in 2018.
The company initially had only five employees.

The company provides software development services.
Its main office is located in Chennai.

IMPORTANT FACT:
The company's internal support project code is SKY-4829.

The company recently expanded its services.
It now provides cloud computing and AI solutions.
The company plans to hire more technical employees.
"""

if __name__ == "__main__":

    print("TASK 2 - SAMPLE DATA")
    print("=" * 40)

    print("Summarisation text loaded")
    print("Classification text loaded")
    print("Extraction text loaded")
    print("Translation text loaded")
    print("Code generation task loaded")
    print("Arithmetic problem loaded")
    print("Logic puzzle loaded")
    print("Context test text loaded")

    print("\nAll sample texts are ready.")
