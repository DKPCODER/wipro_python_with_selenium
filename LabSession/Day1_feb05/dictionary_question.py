# Q1: Create a dictionary with student roll number as key and name as value. Print the dictionary.
def q1():
    dic = {
        101: "Amit",
        102: "Rahul",
        103: "Deepak",
        104: "Priya"
    }
    print(dic)


# Q2: Access the value of a key that exists and one that does not exist.
def q2():
    dic = {101: "Amit", 102: "Rahul"}
    print(dic[101])
    print(dic.get(10))


# Q3: Update the value of an existing key in a dictionary.
def q3():
    dic = {101: "Amit", 102: "Rahul"}
    dic[102] = "Rohan"
    print(dic)


# Q4: Delete a key from a dictionary using del and pop().
def q4():
    dic = {101: "Amit", 102: "Rahul", 103: "Deepak"}
    del dic[101]
    dic.pop(102)
    print(dic)


# Q5: Find the number of key–value pairs in a dictionary.
def q5():
    dic = {101: "Amit", 102: "Rahul", 103: "Deepak"}
    print(len(dic))


# Q6: Print only keys.
def q6():
    dic = {101: "Amit", 102: "Rahul"}
    for k in dic.keys():
        print(k)


# Q7: Print only values.
def q7():
    dic = {101: "Amit", 102: "Rahul"}
    for v in dic.values():
        print(v)


# Q8: Print key–value pairs.
def q8():
    dic = {101: "Amit", 102: "Rahul"}
    for k, v in dic.items():
        print(k, v)


def main():
    print("Q1")
    q1()

    print("\nQ2")
    q2()

    print("\nQ3")
    q3()

    print("\nQ4")
    q4()

    print("\nQ5")
    q5()

    print("\nQ6")
    q6()

    print("\nQ7")
    q7()

    print("\nQ8")
    q8()


if __name__ == "__main__":
    main()
