import logging

from app.huffman import Huffman


def main():
    logging.basicConfig(level="DEBUG")
    huffman = Huffman()
    huffman.encode("../huffman.md", "test.bin")
    huffman.decode("test.bin", "test-decoded.md")


if __name__ == "__main__":
    main()
