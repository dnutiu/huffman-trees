import logging
import collections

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
        frequency_map = collections.Counter(content_bytes)


        return None
