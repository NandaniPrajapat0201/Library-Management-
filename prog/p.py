def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Error: division by zero")
        return None

print(divide(10, 2))   # 5.0
print(divide(10, 0))   # prints error, returns None

def read_int_from_file(path):
    try:
        with open(path, 'r') as f:
            s = f.readline().strip()
            return int(s)
    except FileNotFoundError as e:
        print(f"File missing: {e}")
    except ValueError as e:
        print(f"Could not convert to int: '{s}' -> {e}")
    except Exception as e:              # catch-all (use sparingly)
        print(f"Unexpected error: {e}")
    return None

def safe_compute(a, b):
    try:
        result = a + int(b)   # might raise ValueError
    except ValueError as e:
        print("Bad input for b:", e)
        return None
    else:
        # runs only when no exception occurred
        print("Computation succeeded")
        return result
    finally:
        # always runs (cleanup)
        print("safe_compute finished")

print(safe_compute(5, "3"))
print(safe_compute(5, "x"))