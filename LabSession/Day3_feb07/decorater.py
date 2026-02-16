# decorator example in one file

# decorator function adds extra print before calling original function
def make_pretty(func):
    def inner():
        print("I got decorated")
        func()
    return inner


# applying decorator to vanilla cake function
@make_pretty
def vanillacake():
    print("I am the vanilla cake")


# applying decorator to strawberry cake function
@make_pretty
def strawberrycake():
    print("I am the strawberry cake")


# calling decorated functions
vanillacake()
strawberrycake()
