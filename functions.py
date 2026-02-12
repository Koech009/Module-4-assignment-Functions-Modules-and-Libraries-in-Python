# Task 1
def arithmetic_operations(a, b, power=2, divide=True):
    """
    Performs advanced mathematical operations on two numbers.

    Parameters:
    a (int or float): First number
    b (int or float): Second number
    power (int, optional): Power to raise 'a' to (default is 2)
    divide (bool, optional): Whether to perform division (default is True)

    Returns:
    dict: Results of operations
    """
    results = {
        "sum": a + b,
        "difference": a - b,
        "product": a * b,
        "power": a ** power
    }

    if divide and b != 0:
        results["division"] = a / b
    else:
        results["division"] = "Not possible"

    return results


print(arithmetic_operations(8, 2))  # positional arguments
# both keyword and positional arguments
print(arithmetic_operations(8, 2, power=3))
print(arithmetic_operations(a=10, b=5, divide=False))  # keyword arguments
