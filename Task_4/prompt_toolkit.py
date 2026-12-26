
import os
import json
import requests
from pydantic import BaseModel, ValidationError


# Project folder paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_DIR = os.path.join(BASE_DIR, "data")
PROMPT_DIR = os.path.join(BASE_DIR, "prompts")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

os.makedirs(OUTPUT_DIR, exist_ok=True)

MODEL = "llama3.2:3b"
OLLAMA_URL = "http://localhost:11434/api/chat"


# Load JSON dataset
def load_json(filename):
    file_path = os.path.join(DATA_DIR, filename)

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


# Save results as JSON
def save_json(filename, data):
    file_path = os.path.join(OUTPUT_DIR, filename)

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


# Save results as text
def save_text(filename, content):
    file_path = os.path.join(OUTPUT_DIR, filename)

    with open(file_path, "w", encoding="utf-8") as file:
        file.write(content)


# Send prompt to Ollama
def ask_ollama(prompt, temperature=0, top_p=0.95, json_mode=False):

    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "stream": False,
        "options": {
            "temperature": temperature,
            "top_p": top_p
        }
    }

    if json_mode:
        payload["format"] = "json"

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=300
        )

        response.raise_for_status()

        return response.json()["message"]["content"]

    except requests.exceptions.RequestException as error:
        print("Ollama Error:", error)
        return ""


# Convert model response into JSON
def extract_json(response):

    if not response:
        return None

    response = response.strip()
    response = response.replace("```json", "")
    response = response.replace("```", "")
    response = response.strip()

    try:
        return json.loads(response)

    except json.JSONDecodeError:
        start = response.find("{")
        end = response.rfind("}")

        if start != -1 and end > start:
            try:
                return json.loads(response[start:end + 1])
            except json.JSONDecodeError:
                return None

    return None


# -----------------------------------------
# TASK 1: CLASSIFICATION EXPERIMENT
# -----------------------------------------


def classify_response(response):

    result = extract_json(response)

    # First check JSON response
    if isinstance(result, dict):

        category = result.get("category", "")
        priority = result.get("priority", "")

    else:
        # Handle normal text responses
        category = ""
        priority = ""

        for line in response.splitlines():

            line = line.strip()

            if line.lower().startswith("category:"):
                category = line.split(":", 1)[1].strip()

            elif line.lower().startswith("priority:"):
                priority = line.split(":", 1)[1].strip()

    valid_categories = ["Billing", "Technical", "Account"]
    valid_priorities = ["Low", "Medium", "High"]

    if category not in valid_categories:
        return None

    if priority not in valid_priorities:
        return None

    return {
        "category": category,
        "priority": priority
    }


def classification_experiment(tickets):

    print("\n===== CLASSIFICATION EXPERIMENT =====")

    prompt_files = [
        "classification_v1.txt",
        "classification_v2.txt",
        "classification_v3.txt"
    ]

    all_results = []
    accuracy_results = []

    for prompt_file in prompt_files:

        print("\nTesting:", prompt_file)

        file_path = os.path.join(PROMPT_DIR, prompt_file)

        with open(file_path, "r", encoding="utf-8") as file:
            prompt_template = file.read()

        correct = 0
        invalid = 0
        ticket_results = []

        for ticket in tickets:

            prompt = prompt_template.replace(
                "{ticket}",
                ticket["ticket"]
            )

            response = ask_ollama(
                prompt,
                temperature=0
            )

            prediction = classify_response(response)

            expected_category = ticket["expected_category"]
            expected_priority = ticket["expected_priority"]

            is_correct = False

            if prediction is None:
                invalid += 1

            else:
                if (
                    prediction["category"] == expected_category
                    and prediction["priority"] == expected_priority
                ):
                    correct += 1
                    is_correct = True

            ticket_results.append({
                "ticket_id": ticket["id"],
                "expected_category": expected_category,
                "expected_priority": expected_priority,
                "prediction": prediction,
                "correct": is_correct,
                "raw_response": response
            })

            print(
                "Ticket",
                ticket["id"],
                "- Correct:",
                is_correct
            )

        accuracy = correct / len(tickets) * 100

        accuracy_results.append({
            "prompt": prompt_file,
            "correct": correct,
            "total": len(tickets),
            "accuracy": round(accuracy, 2),
            "invalid_outputs": invalid
        })

        all_results.append({
            "prompt": prompt_file,
            "results": ticket_results
        })

        print(
            "Accuracy:",
            correct,
            "/",
            len(tickets),
            "=",
            round(accuracy, 2),
            "%"
        )

    save_json("classification_results.json", all_results)

    summary = "CLASSIFICATION ACCURACY\n\n"

    for result in accuracy_results:

        summary += (
            f'{result["prompt"]}: '
            f'{result["correct"]}/{result["total"]} '
            f'({result["accuracy"]}%)\n'
        )

    save_text("accuracy_results.txt", summary)

    return accuracy_results


# -----------------------------------------
# TASK 2: REASONING EXPERIMENT
# -----------------------------------------

def reasoning_experiment():

    print("\n===== CHAIN OF THOUGHT EXPERIMENT =====")

    problems = [
        {
            "question": "Ravi has 12 apples and buys 8 more. He gives 5 to his friend. How many apples are left?",
            "answer": 15
        },
        {
            "question": "One pen costs 10 rupees. What is the cost of 7 pens?",
            "answer": 70
        },
        {
            "question": "A class has 40 students. 15 are girls. How many are boys?",
            "answer": 25
        },
        {
            "question": "A car travels 60 km per hour. How far will it travel in 3 hours?",
            "answer": 180
        },
        {
            "question": "Meena has 100 rupees. She spends 35 on a book and 20 on a pen. How much remains?",
            "answer": 45
        }
    ]

    results = []

    for number, problem in enumerate(problems, start=1):

        question = problem["question"]

        normal_prompt = (
            "Solve this word problem and give the answer:\n"
            + question
        )

        step_prompt = (
            "Solve this word problem. Think step by step. "
            "Give a short explanation and final answer:\n"
            + question
        )

        normal_result = ask_ollama(
            normal_prompt,
            temperature=0
        )

        step_result = ask_ollama(
            step_prompt,
            temperature=0
        )

        results.append({
            "problem_id": number,
            "question": question,
            "expected_answer": problem["answer"],
            "normal_response": normal_result,
            "step_by_step_response": step_result
        })

        print("\nProblem:", number)
        print("Normal:", normal_result)
        print("Step by step:", step_result)

    save_json("reasoning_results.json", results)


#-----------------2----------------

def creativity_experiment():

    print("\n===== CREATIVE PROMPT EXPERIMENT =====")

    prompt = (
        "Write a short creative story about a robot "
        "helping a village during a rainy day. "
        "Give the story a title."
    )

    temperatures = [0, 0.7, 1.2]
    top_p_values = [0.3, 0.95]

    results = []

    for temperature in temperatures:

        for top_p in top_p_values:

            print(
                "\nTemperature:",
                temperature,
                "Top-p:",
                top_p
            )

            for run in range(1, 6):

                response = ask_ollama(
                    prompt,
                    temperature=temperature,
                    top_p=top_p
                )

                results.append({
                    "temperature": temperature,
                    "top_p": top_p,
                    "run": run,
                    "response": response
                })

                print("Run", run, "completed")

    save_json("creativity_results.json", results)

    print("Total generations:", len(results))


# -----------------------------------------
# TASK 4: PYDANTIC DATA MODEL
# -----------------------------------------

class ResumeData(BaseModel):

    name: str
    skills: list[str]
    years_experience: int


# -----------------------------------------
# TASK 5: RESUME EXTRACTION
# -----------------------------------------

def resume_experiment(resumes):

    print("\n===== RESUME EXTRACTION EXPERIMENT =====")

    results = []

    plain_invalid = 0
    json_invalid = 0

    for resume in resumes:

        prompt = f"""
Extract the following information from the resume:

Name
Skills
Years of experience

Return JSON with these fields:
name, skills, years_experience.

Do not guess missing information.

Resume:
{resume["paragraph"]}
"""

        # Normal text response
        plain_response = ask_ollama(
            prompt,
            temperature=0
        )

        plain_data = extract_json(plain_response)

        plain_status = "Invalid"
        plain_output = None

        try:

            if plain_data is not None:

                validated = ResumeData.model_validate(
                    plain_data
                )

                plain_output = validated.model_dump()
                plain_status = "Valid"

            else:
                plain_invalid += 1

        except ValidationError:
            plain_invalid += 1

        # JSON mode response
        json_response = ask_ollama(
            prompt,
            temperature=0,
            json_mode=True
        )

        json_data = extract_json(json_response)

        json_status = "Invalid"
        json_output = None

        try:

            if json_data is not None:

                validated = ResumeData.model_validate(
                    json_data
                )

                json_output = validated.model_dump()
                json_status = "Valid"

            else:
                json_invalid += 1

        except ValidationError:
            json_invalid += 1

        results.append({
            "resume_id": resume["id"],
            "expected": resume["expected"],

            "plain_output": {
                "raw_response": plain_response,
                "status": plain_status,
                "data": plain_output
            },

            "json_mode_output": {
                "raw_response": json_response,
                "status": json_status,
                "data": json_output
            }
        })

        print("\nResume:", resume["id"])
        print("Plain output:", plain_status)
        print("JSON mode:", json_status)

    save_json("resume_extraction_results.json", results)

    summary = (
        "RESUME VALIDATION RESULTS\n\n"
        f"Plain mode: {plain_invalid}/5 invalid outputs\n"
        f"JSON mode: {json_invalid}/5 invalid outputs\n"
    )

    save_text("resume_validation_results.txt", summary)

    print("\n", summary)


# -----------------------------------------
# TASK 6: BAD PROMPT IMPROVEMENT
# -----------------------------------------

def bad_prompt_experiment():

    print("\n===== BAD PROMPT IMPROVEMENT =====")

    examples = [

        {
            "name": "Classification",

            "bad": "Read this ticket and tell me what it is about.",

            "improved": """
You are a customer support assistant.
Classify the ticket into Billing, Technical or Account.
Choose priority Low, Medium or High.
Return only JSON with category and priority.

Ticket: My payment was deducted twice.
"""
        },

        {
            "name": "Resume extraction",

            "bad": "Tell me what this resume says.",

            "improved": """
Extract name, skills and years of experience.
Return valid JSON with name, skills and years_experience.
Do not guess missing information.

Resume: Arun is a Python developer with 3 years
of experience. He knows Django and MySQL.
"""
        },

        {
            "name": "Math problem",

            "bad": "Solve this problem and give an answer.",

            "improved": """
Solve this word problem.
Think step by step and show a short calculation.
Give the final numerical answer.

Question: A person has 20 apples and buys 5 more.
How many apples are there now?
"""
        }
    ]

    results = []

    for example in examples:

        bad_response = ask_ollama(
            example["bad"],
            temperature=0
        )

        improved_response = ask_ollama(
            example["improved"],
            temperature=0
        )

        results.append({
            "name": example["name"],
            "bad_prompt": example["bad"],
            "bad_response": bad_response,
            "improved_prompt": example["improved"],
            "improved_response": improved_response
        })

        print("\nExperiment:", example["name"])
        print("Bad prompt:", bad_response)
        print("Improved prompt:", improved_response)

    save_json("bad_prompt_comparison.json", results)


# -----------------------------------------
# MAIN PROGRAM
# -----------------------------------------

def main():

    print("\n====================================")
    print("     PROMPT ENGINEERING TOOLKIT")
    print("====================================")

    print("Model:", MODEL)

    # Check Ollama connection
    try:

        response = requests.get(
            "http://localhost:11434/api/tags",
            timeout=10
        )

        response.raise_for_status()

        models = response.json().get("models", [])

        available_models = [
            model["name"] for model in models
        ]

        if MODEL not in available_models:

            print("Model not found:", MODEL)
            return

        print("Ollama connection successful!")

    except requests.exceptions.RequestException as error:

        print("Connection error:", error)
        return

    # Load datasets
    tickets = load_json("golden_tickets.json")
    resumes = load_json("resumes.json")

    print("\nTickets loaded:", len(tickets))
    print("Resumes loaded:", len(resumes))

    if len(tickets) != 15 or len(resumes) != 5:

        print("Dataset count is incorrect.")
        return

    # Run all experiments
    classification_results = classification_experiment(
        tickets
    )

    reasoning_experiment()

    creativity_experiment()

    resume_experiment(resumes)

    bad_prompt_experiment()

    # Final accuracy report
    print("\n====================================")
    print("       FINAL ACCURACY REPORT")
    print("====================================")

    for result in classification_results:

        print(
            result["prompt"],
            ":",
            result["correct"],
            "/",
            result["total"],
            "(",
            result["accuracy"],
            "%)"
        )

    print("\nAll results saved successfully!")
    print("Output folder:", OUTPUT_DIR)

    print("\nTASK 4 COMPLETED!")


if __name__ == "__main__":

    main()
