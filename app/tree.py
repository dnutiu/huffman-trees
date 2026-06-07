import abc
import heapq
import typing
from functools import total_ordering


class BaseTreeNode(abc.ABC):
    """
    Abstract base tree class that models a huffman tree.
    """

    def __init__(self, weight: int, is_leaf: bool = False):
        self._weight: int = weight
        self._is_leaf: bool = is_leaf

    def weight(self) -> int:
        return self._weight

    def is_leaf(self) -> bool:
        return self._is_leaf


@total_ordering
class LeafNode(BaseTreeNode):
    def __init__(self, byte_element: int, weight: int):
        super().__init__(weight, is_leaf=True)
        self._element: int = byte_element

    def value(self) -> int:
        return self._element

    def __lt__(self, other):
        if not issubclass(other.__class__, BaseTreeNode):
            return NotImplemented
        return self.weight() < other.weight()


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

    def __lt__(self, other):
        if not issubclass(other.__class__, BaseTreeNode):
            return NotImplemented
        return self.weight() < other.weight()

    @staticmethod
    def from_frequency_map(
        frequency_map: dict[int, int],
    ) -> typing.Optional["InternalNode"]:
        """
            Builds the huffman tree from a given frequency map.
        :param frequency_map: The frequency map.
        :return: An internal node representing the root of the tree.
        """
        if not frequency_map:
            return None
        # Create a heap
        binary_heap = []
        for item in frequency_map.items():
            # push item into the heap by frequency and character
            heapq.heappush(binary_heap, LeafNode(byte_element=item[0], weight=item[1]))

        # Build the Huffman tree
        while len(binary_heap) > 1:
            left = heapq.heappop(binary_heap)
            right = heapq.heappop(binary_heap)
            #  internal node by frequency, in order to be traversed
            heapq.heappush(binary_heap, InternalNode(left, right))
        return binary_heap[0]
