def arithmetic_sequence(a, d, n):
    sequence = []
    for n in range(n):
        term = a + n * d
        sequence.append(term)
    return sequence


def geometric_sequence(a, c, n):
    sequence = []
    for n in range(n):
        term = a * (c ** n)
        sequence.append(term)
    return sequence


def main():
    print("Select sequence type:")
    print("1. Arithmetic")
    print("2. Geometric")

    choice = input("Enter 1 or 2: ")

    a = int(input("Enter the first term: "))
    n = int(input("Enter the number of terms: "))

    if choice == "1":
        c = int(input("Enter the common difference: "))
        seq = arithmetic_sequence(a, c, n)
        print("Arithmetic Sequence:", seq)
        print("Sum:", sum(seq))

    elif choice == "2":
        c = int(input("Enter the common ratio: "))
        seq = geometric_sequence(a, c, n)
        print("Geometric Sequence:", seq)
        print("Sum:", sum(seq))

        product = 1
        for num in seq:
            product *= num
        print("Product:", product)

    else:
        print("Invalid selection.")


if __name__ == "__main__":
    main()