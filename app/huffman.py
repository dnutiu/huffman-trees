import logging
from collections import defaultdict

from app.tree import InternalNode


class Huffman:

    def __init__(self):
        self._logger = logging.getLogger("huffman")
        self._logger.debug("Initializing Huffman class")


    def encode(self, file_name: str) -> bytes:
        """
            Encodes a given file into huffman bytes.
        :param file_name: The path to the file name.
        :return: The huffman encoded bytes.
        """
        with open(file_name, "rb") as fh:
            content = fh.read()

        frequency_map = self._build_frequency_map(content)

        root_node = self._build_huffman_tree(frequency_map)
        if root_node is None:
            raise Exception("Can't build Huffman tree")

        character = content[0]

        print("Got character", chr(character), "weight", frequency_map[character])

        encoding = self._encode_character(root_node, character)

        print(encoding)
        return root_node

    def _build_frequency_map(self, content: bytes) -> dict[int, int]:
        """
            Build the frequency map by counting how many times each byte appears in the content.
        :param content: The source content bytes.
        :return: A frequency map dictionary.
        """
        frequency_map = defaultdict(lambda: 0)
        for byte in content:
            frequency_map[byte] += 1
        return frequency_map

    def _build_huffman_tree(self, frequency_map: dict[int, int]) -> InternalNode | None:
        """
            Builds the huffman tree from a given frequency map.
        :param frequency_map: The frequency map.
        :return: An internal node representing the root of the tree.
        """
        return InternalNode.from_frequency_map(frequency_map)

    def _encode_character(self, huffman_tree: InternalNode, character: int) -> int:
        """
            Search for the character in the tree in order get it's encoding bytes.
        :param huffman_tree: The huffman ree
        :param character: The character.
        """
        buffer = []

        return 0
