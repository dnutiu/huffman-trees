import logging
import pickle
from collections import defaultdict
from struct import pack, unpack
from typing import Any

from bitstring import BitArray

from app import utils
from app.tree import InternalNode
from app.utils import Timer


class Huffman:

    def __init__(self):
        self._logger = logging.getLogger("huffman")
        self._logger.debug("Initializing Huffman class")
        self._huffman_tree_root: InternalNode | None = None
        self._encoding_table: dict[int, str] = {}

    def encode(self, file_name: str, destination: str):
        """
            Encodes a given file into huffman bytes and writes it to disk..
        :param file_name: The path to the file name.
        :param destination: The path to the destination file name.
        """
        with open(file_name, "rb") as fh:
            content = fh.read()

        frequency_map = self._build_frequency_map(content)

        self._build_huffman_tree(frequency_map)
        self._build_encoding_table()

        bit_array = BitArray()
        encoding_table = pickle.dumps(self._encoding_table)
        # 2 bytes unsigned integer for the encoding table length
        bit_array.append(pack("<H", len(encoding_table)))
        # the whole encoding table pickled
        bit_array.append(encoding_table)
        # the huffman encoded file contents
        encoded_content = self._get_encoded_file_contents(content)
        if len(encoded_content) % 8 == 0:
            encoded_content_padding_bits = 0
        else:
            encoded_content_padding_bits = 8 - (len(encoded_content) % 8)
        bit_array.append(pack("<B", encoded_content_padding_bits))
        bit_array.append(encoded_content)

        self._write_to_destination_file(bit_array, destination)
        self._logger.info(f"Done encoding {file_name}.")

    def decode(self, file_name: str, destination: str):
        """
            Decodes the source file and writes the decoded content into the destination file.
            File will be overwritten if it exists.
        :param file_name: The source file name.
        :param destination:  The destination file name.
        """
        encoded_content, encoding_table, padding_bits = self._read_encoded_file(file_name)

        decoding_table = self._build_decoding_table(encoding_table)

        buffer = self._decode_file_contents(decoding_table, encoded_content, padding_bits)

        with Timer("Write decoded contents to file", logger=self._logger):
            # Write decoded contents to the file
            with open(destination, "wb") as fh:
                fh.write(buffer)
        self._logger.info(f"Done decoding {file_name}.")

    def _decode_file_contents(self, decoding_table: dict[Any, Any], encoded_content: bytes, padding_bits: int) -> bytearray:
        """
            Decodes the contents of the encoded file.

            It does a brute force scan through the bits and searches in the decoding table for values.
            Uses a simple chunk with raw strings instead of StringIO or raw lists due to speed reasons.

        :param decoding_table: The decoding table.
        :param encoded_content: The encoded content as bytes.
        :param padding_bits: The padded bits.
        :return: The decoded content bytes.
        """
        with Timer(name="Decode file contents", logger=self._logger):
            # Decode file contents
            bit_array = BitArray(encoded_content)
            buffer = bytearray()

            if padding_bits == 0:
                buffer_to_scan = bit_array.b
            else:
                buffer_to_scan = bit_array.b[:-padding_bits]

            chunk = ""
            for item in buffer_to_scan:
                chunk += item
                if chunk in decoding_table:
                    buffer.append(decoding_table[chunk])
                    chunk = ""
            return buffer

    def _build_decoding_table(self, encoding_table: dict[int, str]) -> dict[Any, Any]:
        """
            Builds the decoding table given the encoding table.
        :param encoding_table: The encoding table.
        :return: The decoding table.
        """
        with Timer(name="Build decoding table", logger=self._logger):
            # Reverse encoding table
            decoding_table = {}
            for k, v in encoding_table.items():
                decoding_table[v] = k
            return decoding_table

    def _read_encoded_file(self, file_name: str) -> tuple[bytes, dict[int, str], int]:
        """
            Reads the encoded file.
        :param file_name: The path to the encoded file.
        :return: A tuple of encoded content, encoding table and padding bits.
        """
        with Timer(name="Read encoded file", logger=self._logger):
            with open(file_name, "rb") as fh:
                encoding_table_length = unpack("<H", fh.read(2))[0]
                encoding_table = pickle.loads(fh.read(encoding_table_length))
                padding_bits = unpack("<B", fh.read(1))[0]
                encoded_content = fh.read()
            return encoded_content, encoding_table, padding_bits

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
        """
            Given unencoded contents it encodes them with huffman codes.
        :param content: The raw content bytes.
        :return: The encoded content bytes.
        """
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
