"""Personal Finance Calculator — IIT Gandhinagar PG Diploma AI-ML.

Day 7 PM Assignment: Variables, Data Types & Git
Collects employee salary details, validates inputs, calculates a full
financial breakdown, and optionally compares two employees side-by-side.

Usage:
    python finance_calculator.py
"""


def format_indian(amount):
    """Format a number in the Indian numbering system (lakhs/crores).

    Args:
        amount (float): The monetary amount to format.

    Returns:
        str: Amount formatted as Indian number with ₹ prefix.
             e.g. 1200000 → ₹12,00,000.00
    """
    paise = f"{amount:.2f}"
    rupees, decimals = paise.split(".")
    is_negative = rupees.startswith("-")
    if is_negative:
        rupees = rupees[1:]

    # Last 3 digits form the first group, then groups of 2
    if len(rupees) <= 3:
        formatted = rupees
    else:
        last_three = rupees[-3:]
        remaining = rupees[:-3]
        groups = []
        while remaining:
            groups.append(remaining[-2:])
            remaining = remaining[:-2]
        groups.reverse()
        formatted = ",".join(groups) + "," + last_three

    result = f"₹{formatted}.{decimals}"
    return f"-{result}" if is_negative else result


def get_float_input(prompt, min_val=None, max_val=None):
    """Prompt user for a float input with optional range validation.

    Args:
        prompt (str): The message shown to the user.
        min_val (float, optional): Minimum allowed value (exclusive if 0).
        max_val (float, optional): Maximum allowed value (inclusive).

    Returns:
        float: A validated float entered by the user.
    """
    while True:
        try:
            value = float(input(prompt))
            if min_val is not None and value <= min_val:
                print(f"  ✗ Must be greater than {min_val}. Try again.")
                continue
            if max_val is not None and value > max_val:
                print(f"  ✗ Must be {max_val} or less. Try again.")
                continue
            return value
        except ValueError:
            print("  ✗ Invalid input. Please enter a number.")


def get_string_input(prompt):
    """Prompt user for a non-empty string input.

    Args:
        prompt (str): The message shown to the user.

    Returns:
        str: A non-empty string entered by the user.
    """
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("  ✗ Name cannot be empty. Try again.")


def collect_employee_data(label=""):
    """Collect and validate all financial inputs for one employee.

    Args:
        label (str): Optional label like 'Employee 1' for multi-employee mode.

    Returns:
        dict: Validated employee financial data.
    """
    prefix = f"[{label}] " if label else ""
    print(f"\n{prefix}Enter employee details:")

    employee_name = get_string_input(f"  {prefix}Employee name         : ")
    annual_salary = get_float_input(
        f"  {prefix}Annual salary (₹)    : ", min_val=0
    )
    tax_rate = get_float_input(
        f"  {prefix}Tax bracket (%)      : ", min_val=-1, max_val=50
    )
    monthly_rent = get_float_input(
        f"  {prefix}Monthly rent (₹)     : ", min_val=0
    )
    savings_goal = get_float_input(
        f"  {prefix}Savings goal (%)     : ", min_val=-1, max_val=100
    )

    return {
        "name": employee_name,
        "annual_salary": annual_salary,
        "tax_rate": tax_rate,
        "monthly_rent": monthly_rent,
        "savings_goal": savings_goal,
    }


def calculate_financials(data):
    """Compute all financial metrics from raw employee input data.

    Args:
        data (dict): Raw employee data from collect_employee_data().

    Returns:
        dict: Original data merged with all calculated financial fields.
    """
    monthly_salary = data["annual_salary"] / 12
    tax_deduction = monthly_salary * (data["tax_rate"] / 100)
    post_tax_income = monthly_salary - tax_deduction
    rent_ratio = (data["monthly_rent"] / post_tax_income) * 100 if post_tax_income else 0
    savings_amount = post_tax_income * (data["savings_goal"] / 100)
    disposable_income = post_tax_income - data["monthly_rent"] - savings_amount

    return {
        **data,
        "monthly_salary": monthly_salary,
        "tax_deduction": tax_deduction,
        "post_tax_income": post_tax_income,
        "rent_ratio": rent_ratio,
        "savings_amount": savings_amount,
        "disposable_income": disposable_income,
        "annual_tax": tax_deduction * 12,
        "annual_savings": savings_amount * 12,
        "annual_rent": data["monthly_rent"] * 12,
    }


def calculate_health_score(financials):
    """Calculate a financial health score between 0 and 100.

    Scoring breakdown:
        Rent ratio      < 30%  → 40 pts  |  < 40% → 20 pts  |  else → 0
        Savings rate    > 20%  → 40 pts  |  > 10% → 20 pts  |  else → 0
        Disposable ratio> 20%  → 20 pts  |  > 10% → 10 pts  |  else → 0

    Args:
        financials (dict): Calculated financial data from calculate_financials().

    Returns:
        tuple: (score int, label str) e.g. (80, "Good")
    """
    score = 0

    # Rent ratio score (40 pts)
    if financials["rent_ratio"] < 30:
        score += 40
    elif financials["rent_ratio"] < 40:
        score += 20

    # Savings rate score (40 pts)
    if financials["savings_goal"] > 20:
        score += 40
    elif financials["savings_goal"] > 10:
        score += 20

    # Disposable income as % of post-tax (20 pts)
    if financials["post_tax_income"] > 0:
        disposable_ratio = (
            financials["disposable_income"] / financials["post_tax_income"]
        ) * 100
        if disposable_ratio > 20:
            score += 20
        elif disposable_ratio > 10:
            score += 10

    if score >= 80:
        label = "Excellent"
    elif score >= 60:
        label = "Good"
    elif score >= 40:
        label = "Fair"
    else:
        label = "Needs Attention"

    return score, label


def print_report(financials):
    """Print a formatted financial summary report to the console.

    Args:
        financials (dict): Fully calculated employee financial data.
    """
    health_score, health_label = calculate_health_score(financials)
    w = 50

    print("\n" + "═" * w)
    print("EMPLOYEE FINANCIAL SUMMARY".center(w))
    print("═" * w)
    print(f"  {'Employee':<20}: {financials['name']}")
    print(f"  {'Annual Salary':<20}: {format_indian(financials['annual_salary'])}")
    print("─" * w)
    print("  Monthly Breakdown:")
    print(f"  {'Gross Salary':<20}: {format_indian(financials['monthly_salary'])}")
    tax_label = f"Tax ({financials['tax_rate']}%)"
    print(
        f"  {tax_label:<20}: {format_indian(financials['tax_deduction'])}"
    )
    print(f"  {'Net Salary':<20}: {format_indian(financials['post_tax_income'])}")
    print(
        f"  {'Rent':<20}: {format_indian(financials['monthly_rent'])} "
        f"({financials['rent_ratio']:.1f}% of net)"
    )
    savings_label = f"Savings ({financials['savings_goal']}%)"
    print(
        f"  {savings_label:<20}: {format_indian(financials['savings_amount'])}"
    )
    print(f"  {'Disposable':<20}: {format_indian(financials['disposable_income'])}")
    print("─" * w)
    print("  Annual Projection:")
    print(f"  {'Total Tax':<20}: {format_indian(financials['annual_tax'])}")
    print(f"  {'Total Savings':<20}: {format_indian(financials['annual_savings'])}")
    print(f"  {'Total Rent':<20}: {format_indian(financials['annual_rent'])}")
    print("─" * w)
    print(
        f"  {'Financial Health':<20}: {health_score}/100 — {health_label}"
    )
    print("═" * w)


def print_comparison(emp1, emp2):
    """Print a side-by-side comparison table for two employees.

    Args:
        emp1 (dict): Financials for employee 1.
        emp2 (dict): Financials for employee 2.
    """
    col = 22
    h1 = emp1["name"][:col]
    h2 = emp2["name"][:col]
    score1, label1 = calculate_health_score(emp1)
    score2, label2 = calculate_health_score(emp2)

    sep = "═" * (col + 2)
    print(f"\n{sep}{'  COMPARISON  ':^10}{sep}")
    print(
        f"  {'Metric':<24} {h1:>{col}}    {h2:>{col}}"
    )
    print("─" * (col * 2 + 28))

    rows = [
        ("Annual Salary",   emp1["annual_salary"],    emp2["annual_salary"]),
        ("Monthly Gross",   emp1["monthly_salary"],   emp2["monthly_salary"]),
        ("Tax Deduction",   emp1["tax_deduction"],    emp2["tax_deduction"]),
        ("Net Salary",      emp1["post_tax_income"],  emp2["post_tax_income"]),
        ("Monthly Rent",    emp1["monthly_rent"],     emp2["monthly_rent"]),
        ("Savings/Month",   emp1["savings_amount"],   emp2["savings_amount"]),
        ("Disposable",      emp1["disposable_income"],emp2["disposable_income"]),
    ]

    for label, v1, v2 in rows:
        print(
            f"  {label:<24} {format_indian(v1):>{col}}    {format_indian(v2):>{col}}"
        )

    print("─" * (col * 2 + 28))
    print(
        f"  {'Rent Ratio':<24} {emp1['rent_ratio']:>{col}.1f}%"
        f"    {emp2['rent_ratio']:>{col}.1f}%"
    )
    h1_str = f"{score1}/100 ({label1})"
    h2_str = f"{score2}/100 ({label2})"
    print(
        f"  {'Health Score':<24} {h1_str:>{col}}    {h2_str:>{col}}"
    )


def main():
    """Run the personal finance calculator."""
    print("\n╔══════════════════════════════════════════╗")
    print("║    PERSONAL FINANCE CALCULATOR           ║")
    print("║    IIT Gandhinagar · AI-ML PG Diploma    ║")
    print("╚══════════════════════════════════════════╝")

    mode = input(
        "\nMode:\n  1 — Single employee report\n  2 — Compare two employees\nChoice (1/2): "
    ).strip()

    if mode == "2":
        data1 = collect_employee_data("Employee 1")
        data2 = collect_employee_data("Employee 2")
        emp1 = calculate_financials(data1)
        emp2 = calculate_financials(data2)
        print_report(emp1)
        print_report(emp2)
        print_comparison(emp1, emp2)
    else:
        data = collect_employee_data()
        financials = calculate_financials(data)
        print_report(financials)


if __name__ == "__main__":
    main()
