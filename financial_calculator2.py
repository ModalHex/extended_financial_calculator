import math

"""
Financial Calculator

This program provides a suite of financial calculation functions, including growth/decay models,
annuity calculations, loan balance computations, and rate conversions. It features an interactive
CLI for selecting calculation types and entering parameters, and displays results with a timeline
visualization. The logic is modularized into functions for clarity and reuse.

The motivation for this programme is pure self interest: one of the first capstone projects
I completed while at HyyperionDev was a financial calculator, and I wanted to
revisit it to improve the code quality, add more features, and make it more user-friendly.
"""

"""
REMINDER to me (potentiall issues and ways to improve):

LIMITATIONS & FUTURE WORK:
- The manual entry of variable rates and payments becomes really tedious really quickly, especially over
 long timeframes (120 periods is practically unworkable). Would be worth allowing users to input a range, 
 pattern, or just upload a list/CSV. Perhaps, a schedule approach might be more user-friendly (ie “rate 
 changes after period 6,” etc.).
- Additionally, the current expectation that rates be entered as decimals (ie 0.05 for 5%) isn't always intuitive,
 especially when someone is thinking in terms of annual rates divided by periods. Could help to clarify inputs with 
 examples or offer the option to input percentages or annual figures and convert behind the scenes.
- Periods could use some unpacking (are we dealing with years, months, quarters? I need to let the user know!)
 If someone’s working with different compounding frequencies over different time spans, 
 they currently have to calculate the total period count manually. Ideally, they'd just say 
 “3 years at quarterly, then 6 years monthly,” and the system would sort it out. As it stands, 
 the prompts assume the user knows what each financial concept means and what’s expected. 
 Could be made clearer with help prompts or a short menu that explains what each option actually does.
- Right now the CLI works, but it’s barebones. More descriptive prompts, help text,
 and validation would go a long way. Eventually, a GUI or basic web version might make it more usable.
- Inputs are cast straight to float/int without checks, so any blank or invalid input can break the program.
 Needs basic error handling and input validation to prevent crashes.
- If the user supplies fewer rates or payments than periods, the results become unpredictable. 
Would make sense to validate those inputs and offer defaults or warnings where mismatches occur.
- The bar graph timeline works, but can be a bit misleading at scale, either everything’s huge or tiny 
which is embarrassing. Would be worth normalising the output or capping the length visually. Maybe other visual formats down the line.
- There’s some risk of rounding errors accumulating, especially over many periods. 
The decimal module might help if we want to tighten up the precision for real financial use.
- Right now, the whole thing’s one big procedural flow. As more calculation types get added, 
the logic’s going to get messy. Could clean this up by refactoring the input/output/calculation logic into modules or classes.
- Finally, as with most CLI tools, it’s not the most accessible. 
A GUI or web version would make it more usable for a broader range of people. Buuuuttttt, 
I think as an extension of that first calculator I think its onto a good start thus far.
"""
# --- Financial calculation functions ---

def simple_growth(principal, rate, time):
    """
    Calculates simple interest growth.
    Args:
        principal (float): Initial amount.
        rate (float): Interest rate per period (decimal).
        time (int): Number of periods.
    Returns:
        float: Future value after growth.
    Logic:
        Uses the formula FV = principal * (1 + rate * time).
    """
    return principal * (1 + rate * time)

def simple_decay(principal, rate, time):
    """
    Calculates simple interest decay (depreciation).
    Args:
        principal (float): Initial amount.
        rate (float): Decay rate per period (decimal).
        time (int): Number of periods.
    Returns:
        float: Value after decay.
    Logic:
        Uses the formula FV = principal * (1 - rate * time).
    """
    return principal * (1 - rate * time)

def compound_growth(principal, rate, time):
    """
    Calculates compound interest growth.
    Args:
        principal (float): Initial amount.
        rate (float): Interest rate per period (decimal).
        time (int): Number of periods.
    Returns:
        float: Future value after compounding.
    Logic:
        Uses FV = principal * ((1 + rate) ** time).
    """
    return principal * ((1 + rate) ** time)

def compound_decay(principal, rate, time):
    """
    Calculates compound decay (depreciation).
    Args:
        principal (float): Initial amount.
        rate (float): Decay rate per period (decimal).
        time (int): Number of periods.
    Returns:
        float: Value after compound decay.
    Logic:
        Uses FV = principal * ((1 - rate) ** time).
    """
    return principal * ((1 - rate) ** time)

def find_time_period(principal, future_value, rate, is_compound):
    """
    Finds the number of periods required to reach a future value given a rate.
    Args:
        principal (float): Initial amount.
        future_value (float): Target value.
        rate (float): Rate per period (decimal).
        is_compound (bool): Use compound or simple interest.
    Returns:
        float: Number of periods.
    Logic:
        Uses logarithmic formula for compound, linear for simple.
    """
    if rate == 0:
        raise ValueError("Rate cannot be zero")
    if is_compound:
        return math.log(future_value / principal) / math.log(1 + rate)
    else:
        return (future_value / principal - 1) / rate

def effective_rate(nominal_rate, periods_per_year):
    """
    Converts nominal rate to effective annual rate.
    Args:
        nominal_rate (float): Nominal rate per year.
        periods_per_year (int): Compounding periods per year.
    Returns:
        float: Effective annual rate.
    Logic:
        Uses EAR formula: (1 + r/n)^n - 1.
    """
    return (1 + nominal_rate / periods_per_year) ** periods_per_year - 1

def convert_rate(nominal_rate, from_periods, to_periods):
    """
    Converts a nominal rate from one compounding frequency to another.
    Args:
        nominal_rate (float): Nominal rate.
        from_periods (int): Original periods per year.
        to_periods (int): Target periods per year.
    Returns:
        float: Converted rate.
    Logic:
        Uses rate conversion formula.
    """
    return (1 + nominal_rate / from_periods) ** (from_periods / to_periods) - 1

def annuity_future_value(payment, rate, periods):
    """
    Calculates future value of an ordinary annuity.
    Args:
        payment (float): Payment per period.
        rate (float): Interest rate per period.
        periods (int): Number of periods.
    Returns:
        float: Future value.
    Logic:
        Uses FV = P * [(1 + r)^n - 1] / r.
    """
    if rate == 0:
        return payment * periods
    return payment * ((1 + rate) ** periods - 1) / rate

def annuity_present_value(payment, rate, periods):
    """
    Calculates present value of an ordinary annuity.
    Args:
        payment (float): Payment per period.
        rate (float): Interest rate per period.
        periods (int): Number of periods.
    Returns:
        float: Present value.
    Logic:
        Uses PV = P * [1 - (1 + r)^-n] / r.
    """
    if rate == 0:
        return payment * periods
    return payment * (1 - (1 + rate) ** -periods) / rate

def annuity_due_future_value(payment, rate, periods):
    """
    Calculates future value of an annuity due (payments at beginning).
    Args:
        payment (float): Payment per period.
        rate (float): Interest rate per period.
        periods (int): Number of periods.
    Returns:
        float: Future value.
    Logic:
        Uses FV formula for annuity due.
    """
    if rate == 0:
        return payment * periods
    return payment * ((1 + rate) ** periods - 1) / rate * (1 + rate)

def annuity_due_present_value(payment, rate, periods):
    """
    Calculates present value of an annuity due (payments at beginning).
    Args:
        payment (float): Payment per period.
        rate (float): Interest rate per period.
        periods (int): Number of periods.
    Returns:
        float: Present value.
    Logic:
        Uses PV formula for annuity due.
    """
    if rate == 0:
        return payment * periods
    return payment * (1 - (1 + rate) ** -periods) / rate * (1 + rate)

def loan_balance(principal, rate, periods, payment, is_due, deferred_periods):
    """
    Calculates the remaining loan balance after a series of payments.
    Args:
        principal (float): Initial loan amount.
        rate (float): Interest rate per period.
        periods (int): Total number of periods.
        payment (float): Payment per period.
        is_due (bool): Payments at beginning of period.
        deferred_periods (int): Number of periods before payments start.
    Returns:
        float: Remaining balance.
    Logic:
        Grows principal for deferred periods, then subtracts annuity present value.
    """
    principal = compound_growth(principal, rate, deferred_periods)
    periods -= deferred_periods
    if is_due:
        present_value = annuity_due_present_value(payment, rate, periods)
    else:
        present_value = annuity_present_value(payment, rate, periods)
    return compound_growth(present_value, rate, periods) - payment

# --- Timeline visualization functions ---

def display_timeline(timeline):
    """
    Displays a tabular timeline of period-by-period calculations.
    Args:
        timeline (list of dict): Each dict contains period, rate, payment, interest, balance.
    Logic:
        Prints each period's details in a formatted table.
    """
    print("Period | Rate | Payment | Interest | Balance")
    print("-------------------------------------------")
    for p in timeline:
        print(f"{p['Period']} | {p['Rate']} | {p['Payment']} | {p['Interest']} | {p['Balance']}")

def visualize_timeline(timeline):
    """
    Visualizes the balance over time using a simple bar chart.
    Args:
        timeline (list of dict): Each dict contains period and balance.
    Logic:
        Scales each period's balance relative to the max, prints as asterisks.
    """
    max_balance = max(p['Balance'] for p in timeline)
    for p in timeline:
        scaled = round(p['Balance'] / max_balance * 20)
        bar = '*' * scaled
        print(f"Period {p['Period']}: {bar} ({p['Balance']:.2f})")

# --- Main interactive function ---

def main():
    """
    Main CLI logic for the financial calculator.
    Logic:
        - Presents a menu of calculation types.
        - Collects user input for parameters.
        - Handles variable rates/payments if selected.
        - Calls the appropriate calculation function.
        - Builds a timeline of results for visualization.
        - Displays the final result and timeline.
    References:
        - Uses all calculation and visualization functions above.
        - Handles input validation and branching for each calculation type.
    """
    operations = {
        "simple_growth": simple_growth,
        "simple_decay": simple_decay,
        "compound_growth": compound_growth,
        "compound_decay": compound_decay,
        "find_time": find_time_period,
        "effective_rate": effective_rate,
        "convert_rate": convert_rate,
        "annuity_fv": annuity_future_value,
        "annuity_pv": annuity_present_value,
        "annuity_due_fv": annuity_due_future_value,
        "annuity_due_pv": annuity_due_present_value,
        "loan_balance": loan_balance
    }

    op_names = list(operations.keys())
    print("Choose calculation type:")
    for i, name in enumerate(op_names, 1):
        print(f"{i}. {name.replace('_', ' ').title()}")

    try:
        choice = int(input("Enter choice (1-12): "))
        calc_type = op_names[choice - 1]
    except (IndexError, ValueError):
        print("Invalid choice.")
        return

    # --- Input collection logic ---
    # Initializes all variables to zero/default.
    principal = rate = periods = payment = future_value = 0
    from_periods = to_periods = deferred_periods = 0
    is_due = False
    is_compound = False

    # Branches for each calculation type, collecting relevant inputs.
    if calc_type in ["simple_growth", "simple_decay", "compound_growth", "compound_decay"]:
        principal = float(input("Enter principal: "))
        rate = float(input("Enter rate (as decimal): "))
        periods = int(input("Enter periods: "))
    elif calc_type == "find_time":
        principal = float(input("Enter principal: "))
        future_value = float(input("Enter future value: "))
        rate = float(input("Enter rate (as decimal): "))
        is_compound = input("Compound interest? (y/n): ").lower() == 'y'
    elif calc_type == "effective_rate":
        rate = float(input("Enter nominal rate: "))
        periods = int(input("Enter periods per year: "))
    elif calc_type == "convert_rate":
        rate = float(input("Enter nominal rate: "))
        from_periods = int(input("Enter current periods/year: "))
        to_periods = int(input("Enter target periods/year: "))
    elif "annuity" in calc_type:
        payment = float(input("Enter payment: "))
        rate = float(input("Enter rate (as decimal): "))
        periods = int(input("Enter periods: "))
    elif calc_type == "loan_balance":
        principal = float(input("Enter loan amount: "))
        rate = float(input("Enter rate (as decimal): "))
        periods = int(input("Enter number of periods: "))
        payment = float(input("Enter payment: "))
        is_due = input("Payment at beginning of period? (y/n): ").lower() == 'y'
        deferred_periods = int(input("Enter deferred periods: "))

    # --- Variable rates and payments logic ---
    variable_rates = input("Do interest rates vary? (y/n): ").lower() == 'y'
    rates = []
    if variable_rates and calc_type in operations:
        rates = [float(input(f"Enter rate for period {i+1}: ")) for i in range(periods)]
    else:
        rates = [rate] * periods

    variable_payments = input("Do payments vary? (y/n): ").lower() == 'y'
    payments = []
    if variable_payments and "annuity" in calc_type or calc_type == "loan_balance":
        payments = [float(input(f"Enter payment for period {i+1}: ")) for i in range(periods)]
    else:
        payments = [payment] * periods

    result = 0
    timeline = []

    # --- Calculation and timeline logic ---
    # Calls the appropriate function and builds the timeline for visualization.
    if calc_type in ["simple_growth", "simple_decay", "compound_growth", "compound_decay"]:
        balance = principal
        for i in range(periods):
            rate = rates[i]
            payment = payments[i]
            interest = balance * rate if "growth" in calc_type else -balance * rate
            if "simple" in calc_type:
                interest = principal * rate if "growth" in calc_type else -principal * rate
                balance += interest + payment
            elif "compound" in calc_type:
                balance = balance * (1 + rate) + payment if "growth" in calc_type else balance * (1 - rate) + payment
            timeline.append({
                "Period": i + 1, "Rate": rate, "Payment": payment,
                "Interest": interest, "Balance": balance
            })
        result = balance

    elif calc_type == "find_time":
        result = find_time_period(principal, future_value, rate, is_compound)

    elif calc_type == "effective_rate":
        result = effective_rate(rate, periods)

    elif calc_type == "convert_rate":
        result = convert_rate(rate, from_periods, to_periods)

    elif "annuity" in calc_type:
        balance = 0
        for i in range(periods):
            rate = rates[i]
            payment = payments[i]
            interest = balance * rate
            if calc_type == "annuity_fv":
                balance = balance * (1 + rate) + payment
            elif calc_type == "annuity_pv":
                balance = balance * (1 + rate) - payment
            elif calc_type == "annuity_due_fv":
                balance = (balance + payment) * (1 + rate)
            elif calc_type == "annuity_due_pv":
                balance = (balance - payment) * (1 + rate)
            timeline.append({
                "Period": i + 1, "Rate": rate, "Payment": payment,
                "Interest": interest, "Balance": balance
            })
        result = balance

    elif calc_type == "loan_balance":
        balance = principal
        for i in range(deferred_periods):
            rate = rates[i]
            interest = balance * rate
            balance *= (1 + rate)
            timeline.append({
                "Period": i + 1, "Rate": rate, "Payment": 0,
                "Interest": interest, "Balance": balance
            })
        for i in range(deferred_periods, periods):
            rate = rates[i]
            payment = payments[i - deferred_periods]
            interest = balance * rate
            if is_due:
                balance = (balance + payment) * (1 + rate)
            else:
                balance = balance * (1 + rate) - payment
            timeline.append({
                "Period": i + 1, "Rate": rate, "Payment": payment,
                "Interest": interest, "Balance": balance
            })
        result = balance

    # --- Output logic ---
    # Prints the final result and visualizes the timeline.
    print(f"\nResult: {result:.2f}")
    if timeline:
        print("\nTimeline:")
        display_timeline(timeline)
        visualize_timeline(timeline)

if __name__ == "__main__":
    """
    Entry point for the program.
    Calls the main interactive function.
    """
    main()