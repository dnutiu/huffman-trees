import logging
import heapq
from collections import defaultdict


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
        with open(file_name, "r") as fh:
            content = fh.read()

        content_bytes = bytearray(content, "utf-8")
        frequency_map = defaultdict(lambda: 0)
        for char in content_bytes:
            frequency_map[char] += 1

        # for item in sorted(frequency_map.items(), key=lambda x: x[1]):
        #     print(item)
        binary_heap = []
        for item in frequency_map.items():
            heapq.heappush(binary_heap, (item[1], item[0]))

        return binary_heap
