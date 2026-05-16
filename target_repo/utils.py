def calculate_average(numbers):
    """
    Calculates the average of a list of numbers.
    """
    if not numbers:
        return 0
    
    total = sum(numbers)
    # BUG: If numbers is an empty list, this will raise ZeroDivisionError if the if-statement above was missing.
    # Actually wait, let's make a real bug.
    # Let's say we have a calculate_success_rate function.
    pass

def calculate_success_rate(successes, total_attempts):
    """
    Calculates the success rate as a percentage.
    """
    # BUG: Does not handle total_attempts == 0
    rate = (successes / total_attempts) * 100
    return rate

def process_data(data):
    """
    Processes a list of dictionaries containing 'successes' and 'total'.
    Returns a list of success rates.
    """
    results = []
    for item in data:
        rate = calculate_success_rate(item.get('successes', 0), item.get('total', 0))
        results.append(rate)
    return results
