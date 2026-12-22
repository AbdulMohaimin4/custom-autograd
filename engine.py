from graphviz import Digraph

# scalar value class
class Value:
    def __init__(self, data, _children=(), _op='', label=''):
        self.data = data
        self.grad = 0.0
        self._prev = set(_children)
        self._op = _op
        self.label = label
    
    def __repr__(self):
        return f"Value: (data={self.data})"

    def __add__(self, other):
        out = Value(self.data + other.data, (self, other), '+')
        return out

    def __mul__(self, other):
        out = Value(self.data * other.data, (self, other), '*')
        return out

    def __sub__(self, other):
        out = Value(self.data - other.data, (self, other), '-')
        return out   


def render_graph(root) -> None:
    def trace(root):
        nodes, edges = set(), set()
        def build(v):
            if v not in nodes:
                nodes.add(v)
                for child in v._prev:
                    edges.add((child, v))
                    build(child)
        build(root)
        return nodes, edges

    def draw_dot(root):
        dot = Digraph(format='png', graph_attr={'rankdir':'LR'})

        nodes, edges = trace(root)
        for n in nodes:
            uid = str(id(n))
            dot.node(name=uid, label="{%s | data %.4f}" % (n.label, n.data), shape='record')
            if n._op:
                dot.node(name=uid + n._op, label=n._op)
                dot.edge(uid + n._op, uid)

        for n1, n2 in edges:
            dot.edge(str(id(n1)), str(id(n2)) + n2._op)

        return dot

    dot = draw_dot(root)
    dot.render('graph', cleanup=True)
    print("Graph saved to graph.png")

if __name__ == "__main__":
        
    a = Value(5.0, label='a')
    b = Value(-2.3, label='b')
    c = a * b; c.label = 'c'

    render_graph(c)