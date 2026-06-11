import logging
import os
import argparse

from app.huffman import Huffman


def main():
    parser = argparse.ArgumentParser(
        prog='HuffmanTrees',
        description='A simple demo of Huffman trees.',
        epilog='https://nuculabs.dev')

    parser.add_argument('operation', choices=['encode', 'decode'])
    parser.add_argument("-i", "--input", required=True, help="The input file.")
    parser.add_argument("-o", "--output", required=True, help="The output file.")

    parsed = parser.parse_args()

    logging.basicConfig(level=os.getenv("LOG_LEVEL", default="INFO"))
    huffman = Huffman()
    match parsed.operation:
        case "encode":
            huffman.encode(parsed.input, parsed.output)
        case "decode":
            huffman.decode(parsed.input, parsed.output)


if __name__ == "__main__":
    main()
