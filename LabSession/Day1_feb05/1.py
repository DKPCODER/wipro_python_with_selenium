def in_range(n, a, b):
    return n in range(a, b + 1)


def print_even_1_50():
    for i in range(2, 51, 2):
        print(i)


def sum_1_100():
    s = 0
    for i in range(1, 101):
        s += i
    return s


def div_by_5_1_100():
    for i in range(5, 101, 5):
        print(i)


def list_50_100_step_5():
    return list(range(50, 101, 5))


def square_1_10():
    for i in range(1, 11):
        print(i * i)


def minus10_to_10():
    for i in range(-10, 11):
        print(i)


def main():
    print("for question one")
    print(in_range(10, 5, 20))

    print("for question two")
    print_even_1_50()

    print("for question 3")
    print(sum_1_100())

    print("for question 4")
    div_by_5_1_100()

    print("for question 5")
    print(list_50_100_step_5())

    print("for question 6")
    square_1_10()

    print("for question 7")
    minus10_to_10()


if __name__ == "__main__":
    main()
