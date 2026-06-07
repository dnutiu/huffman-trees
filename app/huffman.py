import logging
import pickle
from collections import defaultdict

from bitstring import BitArray, pack

from app import utils
from app.tree import InternalNode


class Huffman:

    def __init__(self):
        self._logger = logging.getLogger("huffman")
        self._logger.debug("Initializing Huffman class")
        self._huffman_tree_root: InternalNode | None = None
        self._encoding_table: dict[int, str] = {}

    def encode(self, file_name: str, destination: str):
        """
            Encodes a given file into huffman bytes.
        :param file_name: The path to the file name.
        :param destination: The path to the destination file name.
        :return: The huffman encoded bytes.
        """
        with open(file_name, "rb") as fh:
            content = fh.read()

        frequency_map = self._build_frequency_map(content)

        self._build_huffman_tree(frequency_map)
        self._build_encoding_table()

        bit_array = BitArray()
        encoding_table = pickle.dumps(self._encoding_table)
        # 2 bytes unsigned integer for the encoding table length
        bit_array.append(pack("uintbe:16=a", a=len(encoding_table)))
        # the whole encoding table pickled
        bit_array.append(encoding_table)
        # the huffman encoded file contents
        bit_array.append(self._get_encoded_file_contents(content))

        self._write_to_destination_file(bit_array, destination)

    def _write_to_destination_file(self, content: BitArray, destination: str):
        """
            Writes the bytes to the destination file.
        :param content: The content bytes.
        :param destination: The destination file name
        """
        with utils.Timer(name="Write to destination", logger=self._logger):
            with open(destination, "wb") as fh:
                content.tofile(fh)
            self._logger.debug(
                f"Wrote {content.len} bits to destination file: {destination}"
            )

    def _get_encoded_file_contents(self, content: bytes) -> BitArray:
        with utils.Timer(name="Encode source file", logger=self._logger):
            buffer = []
            for byte in content:
                buffer.append(self._encode_byte(byte))
            bit_array = BitArray(bin="".join(buffer))
            return bit_array

    def _build_frequency_map(self, content: bytes) -> dict[int, int]:
        """
            Build the frequency map by counting how many times each byte appears in the content.
        :param content: The source content bytes.
        :return: A frequency map dictionary.
        """
        with utils.Timer(name="Build frequency map", logger=self._logger):
            frequency_map = defaultdict(lambda: 0)
            for byte in content:
                frequency_map[byte] += 1
            return frequency_map

    def _build_huffman_tree(self, frequency_map: dict[int, int]):
        """
            Builds the huffman tree from a given frequency map.
        :param frequency_map: The frequency map.
        :return: An internal node representing the root of the tree.
        """
        with utils.Timer(name="Build huffman tree", logger=self._logger):
            self._huffman_tree_root = InternalNode.from_frequency_map(frequency_map)
            if self._huffman_tree_root is None:
                raise Exception("Can't build Huffman tree")

    def _build_encoding_table(self):
        """
        Builds the encoding table for huffman using a Depth First Search algorithm on the tree.
        """
        with utils.Timer(name="Build encoding table", logger=self._logger):
            stack = []
            root = self._huffman_tree_root
            stack.append([root, []])
            while len(stack) > 0:
                element, encoding = stack.pop()
                if element.is_leaf():
                    self._encoding_table[element.value()] = "".join(encoding)
                else:
                    if (left := element.left()) is not None:
                        stack.append([left, [*encoding, "0"]])
                    if (right := element.right()) is not None:
                        stack.append([right, [*encoding, "1"]])

    def _encode_byte(self, byte: int) -> str:
        """
        Encode the given byte using the huffman tree.
        """
        if byte in self._encoding_table:
            return self._encoding_table[byte]
        raise Exception(
            f"Can't encode byte {byte}. It is not found in the encoding table."
        )
