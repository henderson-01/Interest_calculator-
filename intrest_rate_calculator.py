# Interest rate calculator.


def get_positive_num(prompt, error_msg, is_int=False):
    """Prompts user for a positive number and handles errors."""
    while True:
        try:
            value = int(input(prompt)) if is_int else float(input(prompt))
            if value < 0:
                print(error_msg)
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def main():
    print("\n---Compound Interest Calculator---")

    investment = get_positive_num(
        "\nEnter investment amount £: ", "Investment cannot be less than zero."
    )
    interest_rate = get_positive_num(
        "Enter interest rate %: ", "Interest rate cannot be less than zero."
    )
    years = get_positive_num(
        "Enter duration In (years): ", "Time cannot be less than zero.", is_int=True
    )

    total = investment * pow((1 + interest_rate / 100), years)

    print(
        f"\nTotal balance after {years} years at {interest_rate}% is £: {total:,.2f}\n"
    )


if __name__ == "__main__":
    main()
