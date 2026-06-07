import logging

from app.huffman import Huffman


def main():
    logging.basicConfig(level="DEBUG")
    huffman = Huffman()
    huffman.encode("/home/dnutiu/Downloads/540A1037.CR3", "test.bin")
    huffman.decode("test.bin", "test-decoded.CR3")


if __name__ == "__main__":
    main()
