import logging

from app.huffman import Huffman


def main():
    logging.basicConfig(level="DEBUG")
    huffman = Huffman()
    content = huffman.encode("../huffman.md")
    print(content)

if __name__ == '__main__':
    main()

