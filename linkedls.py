class Node:
    def __init__(self, data):
        self.data = data
        self.next: Node | None = None


def traverse(h):
    curr = h
    while curr:
        print(curr.data, end=" ->")
        curr = curr.next
    print("Null")


node1 = Node(1)
node2 = Node(2)
node3 = Node(3)

node1.next = node2
node2.next = node3
traverse(node1)
