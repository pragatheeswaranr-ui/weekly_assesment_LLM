
import tiktoken
import csv
from pathlib import Path
from data.sample_texts import sample_texts


# Load tokenizer
encoding = tiktoken.get_encoding("cl100k_base")


def count_tokens(text):
    """Calculate word count and token count."""

    words = len(text.split())
    tokens = len(encoding.encode(text))

    words_per_token = words / tokens if tokens > 0 else 0

    return words, tokens, round(words_per_token, 2)


def analyze_texts():
    """Analyze all sample texts and check context window limits."""

    results = []

    for name, text in sample_texts.items():

        words, tokens, ratio = count_tokens(text)

        results.append({
            "text_type": name,
            "words": words,
            "tokens": tokens,
            "words_per_token": ratio,
            "fits_8k": tokens <= 8192,
            "fits_128k": tokens <= 131072
        })

    return results


def save_to_csv(results):
    """Save token analysis results to a CSV file."""

    output_file = Path("outputs/token_comparison.csv")

    with open(output_file, "w", newline="", encoding="utf-8") as file:

        fieldnames = results[0].keys()

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(results)

    print(f"\nResults saved to: {output_file}")


if __name__ == "__main__":

    results = analyze_texts()

    print("\nTOKEN COUNT COMPARISON")
    print("-" * 90)

    print(
        f"{'Text Type':<18} {'Words':<10} {'Tokens':<10} "
        f"{'Words/Token':<14} {'8K':<10} {'128K'}"
    )

    print("-" * 90)

    for result in results:

        print(
            f"{result['text_type']:<18} "
            f"{result['words']:<10} "
            f"{result['tokens']:<10} "
            f"{result['words_per_token']:<14} "
            f"{'Yes' if result['fits_8k'] else 'No':<10} "
            f"{'Yes' if result['fits_128k'] else 'No'}"
        )

    save_to_csv(results)
