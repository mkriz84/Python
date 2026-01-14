def is_prime(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


def check_prime_range(start, end):
    print(f"Prime numbers from {start} to {end}:")
    for num in range(start, end + 1):
        if is_prime(num):
            print(num, end=' ')
    print()


def main():
    try:
        num = int(input("Enter a number to check if it is prime: "))
        if is_prime(num):
            print(f"{num} is a prime number.")
        else:
            print(f"{num} is not a prime number.")
        check_prime_range(1, 10)
    except ValueError:
        print("Please enter a valid integer.")


if __name__ == "__main__":
    main()
