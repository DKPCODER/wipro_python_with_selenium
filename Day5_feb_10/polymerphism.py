class Num:
    def __init__(self, v):
        self.v = v

    def __add__(self, o):
        return Num(self.v + o.v)

    def __sub__(self, o):
        return Num(self.v - o.v)

    def __mul__(self, o):
        return Num(self.v * o.v)

    def __eq__(self, o):
        return self.v == o.v

    def __lt__(self, o):
        return self.v < o.v

    def __gt__(self, o):
        return self.v > o.v

    def __str__(self):
        return str(self.v)


a = Num(10)
b = Num(5)

print(a + b)
print(a - b)
print(a * b)
print(a == b)
print(a < b)
print(a > b)
