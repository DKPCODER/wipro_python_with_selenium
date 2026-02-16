def largest_num(a):
    return max(a)


def remove_even(a):
    return [i for i in a if i % 2 != 0]


def mult(a):
    p = 1
    for i in a:
        p *= i
    return p


def main():
    a = [10, 45, 2, 99, 23, 44, 60]

    print("Largest number:", largest_num(a))
    print("After removing even numbers:", remove_even(a))
    print("Multiplication of list items:", mult(a))


if __name__ == "__main__":
    main()
