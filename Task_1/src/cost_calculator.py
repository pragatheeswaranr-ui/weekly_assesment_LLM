
from pathlib import Path


# API pricing per 1 million tokens (USD)
PRICE_IN = 0.10
PRICE_OUT = 0.50

# Daily chat usage
CHATS_PER_DAY = 1000
INPUT_PER_CHAT = 1500
OUTPUT_PER_CHAT = 400

DAYS_PER_MONTH = 30


def estimate_cost(input_tokens, output_tokens, price_in, price_out):
    """Calculate API cost based on token usage and per-million-token prices."""

    input_cost = (input_tokens / 1_000_000) * price_in
    output_cost = (output_tokens / 1_000_000) * price_out

    total_cost = input_cost + output_cost

    return {
        "input_cost": round(input_cost, 4),
        "output_cost": round(output_cost, 4),
        "total_cost": round(total_cost, 4)
    }


def calculate_monthly_cost():
    """Estimate monthly API cost for customer support chats."""

    daily_input_tokens = CHATS_PER_DAY * INPUT_PER_CHAT
    daily_output_tokens = CHATS_PER_DAY * OUTPUT_PER_CHAT

    monthly_input_tokens = daily_input_tokens * DAYS_PER_MONTH
    monthly_output_tokens = daily_output_tokens * DAYS_PER_MONTH

    daily_cost = estimate_cost(
        daily_input_tokens,
        daily_output_tokens,
        PRICE_IN,
        PRICE_OUT
    )

    monthly_cost = estimate_cost(
        monthly_input_tokens,
        monthly_output_tokens,
        PRICE_IN,
        PRICE_OUT
    )

    return {
        "daily_input_tokens": daily_input_tokens,
        "daily_output_tokens": daily_output_tokens,
        "monthly_input_tokens": monthly_input_tokens,
        "monthly_output_tokens": monthly_output_tokens,
        "daily_cost": daily_cost,
        "monthly_cost": monthly_cost
    }


def save_cost_report(report):
    """Save the monthly cost estimation to a text file."""

    output_file = Path("outputs/cost_estimation.txt")

    with open(output_file, "w", encoding="utf-8") as file:

        file.write("LLM MONTHLY COST ESTIMATION\n")
        file.write("=" * 40 + "\n\n")

        file.write(f"Chats per day: {CHATS_PER_DAY}\n")
        file.write(f"Days per month: {DAYS_PER_MONTH}\n")
        file.write(f"Input price per 1M tokens: ${PRICE_IN}\n")
        file.write(f"Output price per 1M tokens: ${PRICE_OUT}\n\n")

        file.write("TOKEN USAGE\n")
        file.write("-" * 40 + "\n")

        file.write(
            f"Daily input tokens: {report['daily_input_tokens']:,}\n"
        )
        file.write(
            f"Daily output tokens: {report['daily_output_tokens']:,}\n"
        )
        file.write(
            f"Monthly input tokens: {report['monthly_input_tokens']:,}\n"
        )
        file.write(
            f"Monthly output tokens: {report['monthly_output_tokens']:,}\n\n"
        )

        file.write("COST DETAILS\n")
        file.write("-" * 40 + "\n")

        file.write(
            f"Daily input cost: ${report['daily_cost']['input_cost']:.2f}\n"
        )
        file.write(
            f"Daily output cost: ${report['daily_cost']['output_cost']:.2f}\n"
        )
        file.write(
            f"Daily total cost: ${report['daily_cost']['total_cost']:.2f}\n\n"
        )

        file.write(
            f"Monthly input cost: ${report['monthly_cost']['input_cost']:.2f}\n"
        )
        file.write(
            f"Monthly output cost: ${report['monthly_cost']['output_cost']:.2f}\n"
        )
        file.write(
            f"Monthly total cost: ${report['monthly_cost']['total_cost']:.2f}\n"
        )

    print(f"\nCost report saved to: {output_file}")


if __name__ == "__main__":

    report = calculate_monthly_cost()

    print("\nLLM MONTHLY COST ESTIMATION")
    print("=" * 45)

    print(f"Chats per day: {CHATS_PER_DAY:,}")
    print(f"Monthly chats: {CHATS_PER_DAY * DAYS_PER_MONTH:,}")

    print("\nTOKEN USAGE")
    print("-" * 45)

    print(f"Daily input tokens: {report['daily_input_tokens']:,}")
    print(f"Daily output tokens: {report['daily_output_tokens']:,}")

    print(f"Monthly input tokens: {report['monthly_input_tokens']:,}")
    print(f"Monthly output tokens: {report['monthly_output_tokens']:,}")

    print("\nCOST DETAILS")
    print("-" * 45)

    print(f"Daily cost: ${report['daily_cost']['total_cost']:.2f}")
    print(f"Monthly input cost: ${report['monthly_cost']['input_cost']:.2f}")
    print(f"Monthly output cost: ${report['monthly_cost']['output_cost']:.2f}")

    print(f"Monthly total cost: ${report['monthly_cost']['total_cost']:.2f}")

    save_cost_report(report)
