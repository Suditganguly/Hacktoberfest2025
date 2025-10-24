# Hacktoberfest 2025 - Simple Python Program
# Contribute by improving this script! (add features, fix bugs, or make it cooler)

def greet(name: str) -> str:
    """Return a friendly Hacktoberfest greeting."""
    return f"🎉 Hello, {name}! Welcome to Hacktoberfest 2025! 🎃"

def add_numbers(a: float, b: float) -> float:
    """Add two numbers and return the result."""
    return a + b

def main():
    print("=== Hacktoberfest 2025 Demo ===")
    name = input("Enter your name: ")
    print(greet(name))

    try:
        a = float(input("Enter a number: "))
        b = float(input("Enter another number: "))
        print(f"The sum of {a} and {b} is {add_numbers(a, b)}")
    except ValueError:
        print("❌ Please enter valid numbers!")

if __name__ == "__main__":
    main()
