def is_odd_even(n):
    if n % 2 == 0:
        return "even"
    else:
        return "odd"

def main():
    try:
        num = int(input("Enter a number to check if it is odd or even: "))
        result = is_odd_even(num)
        print(f"{num} is {result}.")
    except ValueError:
        print("Please enter a valid integer.")

if __name__ == "__main__":
    main()
