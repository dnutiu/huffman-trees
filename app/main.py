import logging
import os

from app.huffman import Huffman


def main():
    logging.basicConfig(level=os.getenv("LOG_LEVEL", default="INFO"))
    huffman = Huffman()
    huffman.encode("/home/dnutiu/Downloads/CHANGES.txt", "test.bin")
    huffman.decode("test.bin", "test-decoded.txt")


if __name__ == "__main__":
    main()
