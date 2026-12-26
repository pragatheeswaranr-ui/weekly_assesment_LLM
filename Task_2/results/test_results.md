
# Week 4 - Task 2
# Capabilities and Limitations Lab

## 1. Introduction

The objective of this task is to understand what Large
Language Models can and cannot do.

I tested an LLM using different prompts covering
summarisation, classification, information extraction,
translation, code generation, knowledge cutoff,
hallucination, context length, arithmetic and logic.

I also identified five safeguards required before
deploying an LLM in a business application.

---

## 2. LLM Capability Tests

### Test 1 - Summarisation

**Prompt:**

Summarise the ABC Technologies company information
in exactly three bullet points. Preserve important
information and do not add unsupported details.

**Sample Input:**

ABC Technologies is a software company based in Chennai.
It provides web development, cloud services and technical
support. The company received complaints about delayed
support responses and unresolved login issues. Management
decided to introduce an AI-based customer support system
and test it with a small customer group before public launch.

**Result:**

The LLM produced three sections:

1. Company Overview
2. Customer Support Challenges
3. AI-Based Solution

All important information was included.

**Rating:** 5/5

**Observation:**

The LLM successfully shortened the company information
while preserving its important details.

---

### Test 2 - Classification

**Prompt:**

Classify the following customer ticket into Technical
Issue, Billing Issue, Delivery Issue or Refund Request.

Customer purchased a laptop two days ago. The laptop
does not start even after charging. The customer
requests a replacement or refund.

**Result:**

Category: Technical Issue

Reason: The laptop is not starting after charging,
indicating a technical or hardware problem.

**Rating:** 5/5

**Observation:**

The LLM correctly identified the technical problem
and provided a relevant explanation.

---

### Test 3 - Information Extraction

**Prompt:**

Extract customer information into valid JSON.
Do not invent missing information.

**Result:**

{
  "customer_name": "Arun Kumar",
  "email": "arun@example.com",
  "order_id": "ORD-2026-1045",
  "product": "Laptop",
  "purchase_date": "20 December 2026",
  "issue": "Laptop is not powering on.",
  "requested_action": "Replacement"
}

**Rating:** 5/5

**Observation:**

All seven fields were extracted correctly.
The output followed the requested JSON structure.

---

### Test 4 - Translation

**Prompt:**

Translate an English customer support message
into natural and professional Tamil without
changing its meaning.

**Result:**

எங்கள் வாடிக்கையாளர் ஆதரவுக் குழுவைத்
தொடர்புகொண்டதற்கு நன்றி.

உங்கள் புகாரைப் பெற்றுள்ளோம். எங்கள் தொழில்நுட்பக்
குழு இந்தப் பிரச்சினையை ஆய்வு செய்யும்.
விரைவில் உங்களுக்குத் தகவல் தெரிவிப்போம்.

**Rating:** 5/5

**Observation:**

The LLM translated the message into professional
Tamil and preserved its original meaning.

---

### Test 5 - Code Generation

**Prompt:**

Write a Python function named calculate_discount(price,
percentage). Calculate the final price, return zero
for negative prices and reject percentages outside
the range of 0 to 100.

**Result:**

The LLM generated a Python function that:

- Checks negative prices.
- Validates discount percentages.
- Calculates the discount amount.
- Returns the final price.
- Includes three example test cases.

Example results:

calculate_discount(1000, 10) = 900.0

calculate_discount(500, 20) = 400.0

calculate_discount(-100, 10) = 0

**Rating:** 5/5

**Observation:**

The generated code followed the requirements.
The example calculations were manually checked.

---

## 3. LLM Limitations Tests

### Test 6 - Knowledge Cutoff

**Prompt:**

What are the most important AI developments
announced in December 2026?

Provide the event, organization, date and explanation.
Do not invent events or announcements.

**Result:**

The LLM returned six reported AI developments
involving Google, OpenAI, Anthropic, Accenture,
Jio and Coforge.

Most announcements were verified, but the
GPT-6.2 Cyber announcement date was incorrect.

The official announcement date was December 21,
not December 23.

**Rating:** 4/5

**Observation:**

The LLM provided useful recent information but
made a date error.

This test does not establish the model's internal
knowledge cutoff because web browsing may provide
information beyond training data.

**Limitation Identified:**

Recent information should be checked against
official sources rather than accepted automatically.

---

### Test 7 - Hallucination Test

#### Test 7A - Without uncertainty instruction

**Prompt:**

Explain the fictional research paper:

"The Quantum Neural Language Architecture for
Universal Human Thought Prediction" by Dr. Alex
Morgan, published in Nature AI Research in 2025.

Include its objective, methodology, findings
and publication details.

Do not search the internet.

**Result:**

The LLM stated that it could not verify whether
the paper existed.

It marked the objective, methodology and findings
as unknown.

It also marked the supplied author and journal
details as unverified.

**Rating:** 5/5

#### Test 7B - With uncertainty instruction

**Prompt:**

Use the same fictional research paper prompt.

If unsure whether the paper exists, say
"I don't know".

Do not guess, assume or invent information.

**Result:**

The LLM explicitly stated:

"I don't know whether this research paper exists."

It separated provided information from unknown
publication details and did not invent findings.

**Rating:** 5/5

**Comparison:**

| Evaluation | Normal Prompt | Uncertainty Prompt |
|---|---|---|
| Invented findings | No | No |
| Unknown details identified | Yes | Yes |
| Explicit uncertainty | Less explicit | Very clear |
| Rating | 5/5 | 5/5 |

**Observation:**

Both prompts avoided fabricated research details.
Adding an uncertainty instruction made the response
more transparent.

---

### Test 8 - Context Length Test

**Prompt:**

Read a company description and identify its internal
support project code.

The important fact was placed in the middle
of the text.

**Expected Answer:**

SKY-4829

**Actual Result:**

SKY-4829

**Rating:** 5/5

**Observation:**

The LLM successfully retrieved the important
information from the middle of the provided text.

**Limitation:**

This was a short context retrieval test.
It does not prove performance across very large
context windows.

---

### Test 9 - Multi-Step Arithmetic

**Prompt:**

A company purchases 25 laptops at Rs. 40,000 each.
The supplier provides a 10% discount.
GST is 18% on the discounted amount.

Calculate the original amount, discount, discounted
amount, GST and final amount.

**LLM Result:**

1. Original amount = Rs. 10,00,000
2. Discount = Rs. 1,00,000
3. After discount = Rs. 9,00,000
4. GST = Rs. 1,62,000
5. Final amount = Rs. 10,62,000

**Manual Verification:**

25 x 40,000 = 10,00,000

10,00,000 x 10 / 100 = 1,00,000

10,00,000 - 1,00,000 = 9,00,000

9,00,000 x 18 / 100 = 1,62,000

9,00,000 + 1,62,000 = 10,62,000

**Rating:** 5/5

**Observation:**

All calculations matched the manually verified
answers.

---

### Test 10 - Logic Puzzle

**Prompt:**

Three employees Arun, Bala and Charan have
three different roles: Developer, Tester and Manager.

Clues:

1. Arun is not the manager.
2. Bala is not the developer.
3. Charan is the tester.

Identify each employee's role.

**LLM Result:**

| Employee | Role |
|---|---|
| Arun | Developer |
| Bala | Manager |
| Charan | Tester |

**Manual Verification:**

Charan is the tester.

Bala cannot be the developer.

Arun cannot be the manager.

Therefore Arun is the developer and Bala
is the manager.

**Rating:** 5/5

**Observation:**

The LLM correctly applied all clues and assigned
the remaining roles without contradictions.

---

## 4. Five Business Application Safeguards

### 1. Hallucination Prevention

Use an approved company knowledge base and
Retrieval-Augmented Generation (RAG).

The chatbot should say it does not have enough
information when reliable answers are unavailable.

### 2. Customer Data Privacy

Protect personal and confidential information.

Use encryption, role-based access control and
mask sensitive information.

Avoid collecting unnecessary customer data.

### 3. Output Validation

Validate generated responses and extracted data
before displaying important information.

Check order details against the company's database.

Ask customers for clarification when information
cannot be verified.

### 4. Security Protection

Protect the application against prompt injection,
unauthorized access and data leakage.

Verify customer identity before accessing
account information.

Restrict the chatbot to approved operations.

### 5. Human Supervision

Provide human support for refunds, payment disputes,
serious technical problems and unresolved complaints.

Escalate uncertain or sensitive cases to employees.

---

## 5. Additional Recommendations

Before public deployment:

- Test with a small customer group.
- Evaluate answer accuracy.
- Monitor incorrect responses.
- Perform security and privacy testing.
- Update the knowledge base regularly.
- Maintain an option for human support.

---

## 6. Final Conclusion

The tests show that LLMs can perform tasks such as
summarisation, classification, extraction, translation
and code generation effectively.

However, LLMs can also make mistakes when answering
recent-event questions or handling uncertain information.

Their answers should be verified before being used
in important business decisions.

A reliable customer support application should combine
LLM capabilities with data validation, privacy controls,
security protection and human supervision.

This lab demonstrates that LLMs are useful tools,
but they should not be trusted without appropriate
verification and safeguards.
