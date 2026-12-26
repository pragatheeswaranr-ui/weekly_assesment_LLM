
# Task 4 - Prompt Engineering Toolkit

## 1. Project Overview

This project demonstrates different prompt engineering techniques using a local Large Language Model (LLM).

Ollama is used to run the Llama 3.2 3B model locally.

The main objective is to understand how prompt design, sampling settings and structured output affect LLM responses.

## 2. Dataset

The project uses:

- 15 customer support tickets.
- 3 categories: Billing, Technical and Account.
- 3 priority levels: Low, Medium and High.
- 5 resume paragraphs with expected JSON outputs.

The golden dataset is manually prepared and used to measure classification accuracy.

## 3. Prompt Classification

Three prompt versions are tested using temperature 0.

### V1 - Basic Prompt

A simple prompt asking the model to identify the ticket category and priority.

### V2 - Structured Prompt

The prompt includes:

- Role
- Task
- Categories
- Priority rules
- Constraints
- Output format

### V3 - Few-Shot Prompt

Three examples are provided to demonstrate the expected classification pattern.

### Actual Classification Results

| Prompt | Correct | Accuracy |
|---|---:|---:|
| V1 - Basic | 5/15 | 33.33% |
| V2 - Structured | 10/15 | 66.67% |
| V3 - Few-Shot | 12/15 | 80.00% |

The few-shot prompt achieved the highest accuracy in this experiment.

The results show that providing examples and clear instructions helped the model classify tickets more accurately.

## 4. Chain-of-Thought Experiment

Five mathematical word problems are tested using two prompt styles:

1. Normal prompt.
2. Prompt with the instruction "Think step by step".

Both responses are saved and compared.

This experiment helps understand how different reasoning instructions affect the model's explanations and answers.

## 5. Creative Text Generation

A creative writing prompt is tested using different sampling settings.

### Temperature values

- 0
- 0.7
- 1.2

### Top-p values

- 0.3
- 0.95

Five generations are performed for every temperature and top-p combination.

Total generations:

3 temperatures x 2 top-p values x 5 runs = 30 generations.

The results are saved for comparison.

Lower temperature generally produces more predictable responses, while higher temperature allows more variation.

Top-p controls the range of tokens considered during generation.

## 6. Resume Extraction and JSON Validation

Five resume paragraphs are used to extract:

- Name
- Skills
- Years of experience

Two approaches are compared:

1. Normal text response.
2. JSON mode response.

Pydantic is used to validate the extracted information.

### Actual Validation Results

| Method | Invalid Outputs |
|---|---:|
| Plain response | 0/5 |
| JSON mode | 0/5 |

Both methods returned valid outputs for all five resumes in this experiment.

JSON mode helps request structured output, while Pydantic checks whether the returned data matches the expected structure.

## 7. Bad Prompt Improvements

Three unclear prompts are compared with improved prompts.

The examples cover:

- Customer ticket classification.
- Resume information extraction.
- Mathematical problem solving.

The improved prompts include clearer instructions and expected output formats.

The responses are saved in `bad_prompt_comparison.json`.

## 8. Implementation Decisions

- Ollama is used because it allows the model to run locally without an external API key.
- Llama 3.2 3B is selected because it is already available in the local environment.
- NumPy or external classification libraries are not used for ticket prediction.
- Temperature 0 is used for classification to reduce randomness.
- Three different prompt styles are tested to compare their performance.
- Pydantic is used to validate resume extraction results.
- JSON mode is tested to understand structured output generation.
- Results are automatically saved in JSON and text files.

## 9. Limitations

- The experiments use a small dataset of 15 tickets and 5 resumes.
- Results may change depending on model responses and generation settings.
- Accuracy values represent this particular experiment and are not guaranteed for other datasets.
- A valid JSON response does not automatically mean that the extracted information is correct.

## 10. How to Run

### Requirements

- Python
- Ollama
- Llama 3.2 3B
- requests
- pydantic

### Run the project

Make sure Ollama is running.

Check the available model:

```powershell
ollama list
```

Run the Python program:

```powershell
py prompt_toolkit.py
```

All experiment results are automatically saved in the output folder.

## 11. Output Files

| File | Description |
|---|---|
| accuracy_results.txt | Classification accuracy |
| classification_results.json | Ticket classification results |
| reasoning_results.json | Reasoning experiment results |
| creativity_results.json | Creative generation results |
| resume_extraction_results.json | Extracted resume information |
| resume_validation_results.txt | Pydantic validation counts |
| bad_prompt_comparison.json | Bad and improved prompt comparison |

## 12. Conclusion

This project demonstrates how prompt engineering techniques influence LLM responses.

The experiments compare zero-shot and few-shot prompting, reasoning instructions, sampling parameters and structured JSON output.

In the classification experiment, the few-shot prompt achieved 80% accuracy, compared with 33.33% for the basic prompt.

The project also demonstrates the importance of validating structured outputs using Pydantic.

Overall, the experiments provide practical experience with prompt engineering using a locally running LLM.
