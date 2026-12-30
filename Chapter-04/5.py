#Python supports multiple inheritance and uses Method Resolution Order (MRO) to determine which parent method gets called.
class A:
    def show(self):
        print("A")


class B(A):
    pass


class C(A):
    def show(self):
        print("C")


class D(B, C):
    pass


obj = D()

obj.show()

print(D.mro())