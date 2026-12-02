def simple_calculator(a: float, b: float, op: str) -> float:
    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        if b == 0:
            return float('inf')
        return a / b
    return None

print(simple_calculator(10, 5, '*'))