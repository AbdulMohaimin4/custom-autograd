# scalar value class
class Value:
    def __init__(self, data: float, children: list | None = []):
        self.data = data
        self.grad = 0.0
        self._children = children

    def __repr__(self):
        return f"Value: {self.data}"

    def __add__(self, other):
        value = Value((self.data + other.data), [self, other])
        return value

    

if __name__ == "__main__":
        
    a = Value(1.0)
    b = Value(2.0)
    print(a._children is b._children) # problematic: a and b must not point to the same children nodes in memory
