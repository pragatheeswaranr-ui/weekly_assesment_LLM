
from src.token_counter import analyze_texts, save_to_csv
from src.cost_calculator import calculate_monthly_cost, save_cost_report


def main():

    print("\n========== WEEK 4 - TASK 1 ==========")

    # Token analysis
    print("\n1. TOKEN ANALYSIS")

    token_results = analyze_texts()

    print("-" * 75)
    print(
        f"{'Text Type':<18} {'Words':<10} {'Tokens':<10} "
        f"{'Words/Token':<14} {'8K':<8} {'128K'}"
    )
    print("-" * 75)

    for result in token_results:

        print(
            f"{result['text_type']:<18}"
            f"{result['words']:<10}"
            f"{result['tokens']:<10}"
            f"{result['words_per_token']:<14}"
            f"{'Yes' if result['fits_8k'] else 'No':<8}"
            f"{'Yes' if result['fits_128k'] else 'No'}"
        )

    save_to_csv(token_results)

    # Monthly cost calculation
    print("\n2. MONTHLY COST ESTIMATION")

    report = calculate_monthly_cost()

    print(f"Daily chats: 1,000")
    print(f"Monthly chats: 30,000")

    print(
        f"Monthly input tokens: "
        f"{report['monthly_input_tokens']:,}"
    )

    print(
        f"Monthly output tokens: "
        f"{report['monthly_output_tokens']:,}"
    )

    print(
        f"Monthly input cost: "
        f"${report['monthly_cost']['input_cost']:.2f}"
    )

    print(
        f"Monthly output cost: "
        f"${report['monthly_cost']['output_cost']:.2f}"
    )

    print(
        f"Total monthly cost: "
        f"${report['monthly_cost']['total_cost']:.2f}"
    )

    save_cost_report(report)

    print("\n========== TASK 1 COMPLETED ==========")


if __name__ == "__main__":
    main()
