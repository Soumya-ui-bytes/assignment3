def swap_numbers(a, b):
    print(f"Before swapping: a = {a}, b = {b}")
    a, b = b, a
    print(f"After swapping: a = {a}, b = {b}")


def main():
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    swap_numbers(num1, num2)


if __name__ == "__main__":
    main()