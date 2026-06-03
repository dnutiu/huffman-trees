import abc
from functools import total_ordering


class BaseTreeNode(abc.ABC):
    """
        Abstract base tree class that models a huffman tree.
    """

    def __init__(self, weight: int, is_leaf: bool = False):
        self._weight: int = weight

    def weight(self) -> int:
        return self._weight

    def is_leaf(self) -> bool:
        return False

class LeafNode(BaseTreeNode):
    def __init__(self, byte_element: int, weight: int):
        super().__init__(weight, is_leaf=True)
        self._element: int = byte_element

    def value(self) -> int:
        return self._element

class InternalNode(BaseTreeNode):
    def __init__(self, left: BaseTreeNode, right: BaseTreeNode):
        weight = left.weight() + right.weight()
        super().__init__(weight, is_leaf=False)
        self._weight = weight
        self._left = left
        self._right = right

    def left(self):
        return self._left

    def right(self):
        return self._right

@total_ordering
class Tree(BaseTreeNode):
    def __init__(self, base_node: BaseTreeNode):
        super().__init__(base_node.weight(), False)
        self._base = base_node

    @staticmethod
    def from_leaf(element: int, weight: int) -> "Tree":
        return Tree(LeafNode(element, weight))

    @staticmethod
    def from_internal(left: BaseTreeNode, right: BaseTreeNode) -> "Tree":
        return Tree(InternalNode(left, right))

    def __eq__(self, other):
        if not isinstance(other, BaseTreeNode):
            return NotImplemented
        return self.weight() == other.weight()

    def __lt__(self, other):  # Only need these two!
        if not isinstance(other, BaseTreeNode):
            return NotImplemented
        return self.weight() < other.weight()