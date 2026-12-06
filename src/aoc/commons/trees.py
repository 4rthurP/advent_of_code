from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from collections.abc import Iterable


class Node:
    name: Any
    parent: Node | None
    children: set[Node]

    def __init__(self, name: Any, parent: Node | None = None):
        self.name = name
        self.parent = parent
        self.children = set()
        if parent:
            parent.add(self)

    def add(self, child: Node):
        self.children.add(child)

    def update(self, children: Iterable[Node]):
        self.children.update(children)

    def nodes(self, children: set[Node]):
        self.children = children

    @property
    def path(self) -> list:
        node, out = self, []
        while node:
            out.append(node.name)
            node = node.parent
        return out[::-1]

    def __eq__(self, other: Any):
        if not isinstance(other, Node):
            return False
        if other.name != self.name:
            return False
        if len(other.children) != len(self.children):
            raise ValueError("Two nodes with the same name having different content is not possible.")

        return True

    def __hash__(self):
        return hash(str(self))
    
    def __repr__(self):
        return f"Node {self.name}: {[str(c) for c in self.children]}"