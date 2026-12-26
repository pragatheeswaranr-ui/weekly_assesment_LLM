
# Week 4 - Task 1: Models, Tokens and Cost

## 1. Project Overview

This project explores Large Language Models (LLMs),
tokenization, context windows and API cost estimation.

The main objective is to understand how different
LLM families work and measure token usage and cost
using Python.

## 2. Technologies Used

- Python
- tiktoken
- CSV
- Markdown

## 3. Project Structure

```text
Task_1/
|
|-- data/
|   |-- sample_texts.py
|
|-- src/
|   |-- token_counter.py
|   |-- cost_calculator.py
|
|-- outputs/
|   |-- token_comparison.csv
|   |-- cost_estimation.txt
|
|-- research/
|   |-- model_comparison.md
|
|-- main.py
|-- requirements.txt
|-- README.md
|-- .gitignore
```

## 4. Installation

Create a virtual environment:

```bash
py -m venv venv
```

Activate the environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
py -m pip install -r requirements.txt
```

## 5. Token Counting

The project uses the tiktoken library with
the cl100k_base encoding.

Five types of text were tested:

1. Sentence
2. Paragraph
3. Page
4. JSON
5. Tamil sentence

### Token Count Results

| Text Type | Words | Tokens | Words per Token |
|---|---:|---:|---:|
| Sentence | 9 | 10 | 0.90 |
| Paragraph | 35 | 45 | 0.78 |
| Page | 124 | 155 | 0.80 |
| JSON | 24 | 58 | 0.41 |
| Tamil Sentence | 6 | 87 | 0.07 |

The results show that token counts depend on
the text and the tokenizer.

Tamil text required more tokens than English text
in this particular tokenizer.

## 6. Context Window Comparison

Context window means the maximum number of tokens
a model can process in one request.

For this project:

- 8K context window = 8,192 tokens
- 128K context window = 131,072 tokens

All five sample texts fit within both context windows.

The combined token count is 355 tokens,
which also fits within both limits.

## 7. Cost Estimation

The cost calculator estimates API usage for
a customer-support application.

### Assumptions

- Chats per day: 1,000
- Input tokens per chat: 1,500
- Output tokens per chat: 400
- Days per month: 30
- Input price per 1M tokens: $0.10
- Output price per 1M tokens: $0.50

### Monthly Calculation

Monthly input tokens:

45,000,000

Monthly output tokens:

12,000,000

Input cost:

$4.50

Output cost:

$6.00

Total monthly cost:

$10.50

These prices are illustrative model-specific API
rates and should be checked against the official
pricing page before production use.

## 8. Model Family Comparison

Four major model families were studied:

- GPT - OpenAI
- Claude - Anthropic
- Llama - Meta
- Gemini - Google

Refer to research/model_comparison.md for the
detailed comparison, official references and
recommendations.

## 9. Model Recommendations

### Public Customer-Support Bot

Recommended: OpenAI GPT through its API.

Reason: API integration, text generation, tool
calling and managed infrastructure.

### Private On-Premise Tool

Recommended: Meta Llama.

Reason: Open weights, self-hosting, customization
and greater control over deployment.

## 10. Key Learnings

- Foundation models support multiple language tasks.
- Tokens are the basic units processed by LLMs.
- Token usage affects API cost.
- Different languages can have different token counts.
- Context windows determine how much information
  a model can process at once.
- Model selection depends on cost, performance,
  privacy and deployment requirements.

## 11. Official References

- OpenAI: https://developers.openai.com/api/docs/models
- OpenAI Pricing: https://openai.com/api/pricing/
- Anthropic: https://platform.claude.com/docs/en/models/overview
- Meta Llama: https://www.llama.com/
- Google Gemini: https://ai.google.dev/gemini-api/docs/models
