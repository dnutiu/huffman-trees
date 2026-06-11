# Self Study of Huffman Trees

![](./docs/thumb.jpg)

---

This is a self study of Huffman Trees, all the code was written manually and without AI.

It implements encoding and encoding of binary files using huffman codes.

It also uses a custom file header where it writes:
- 2 bytes: Encoding table length
- N bytes: Encoding table (Python pickle)
- 1 byte: Number of padding bits added to the encoded content
- N bytes: The encoded content, all bytes until the end of the file.

# Compression Ratio

On huffman.md file if compressed by this code I have achieved a compression ratio of ~40%. 

On a PNG file the compression didn't work, mainly because PNGs are already optimized and compressed.

# Usage

You can test the program from its CLI interface.

```shell
(HuffmanTrees) ➜  HuffmanTrees git:(master) ✗ python main.py 
usage: HuffmanTrees [-h] -i INPUT -o OUTPUT {encode,decode}
HuffmanTrees: error: the following arguments are required: operation, -i/--input, -o/--output
```

### Resources

- https://codingchallenges.substack.com/p/from-the-challenges-huffman
- https://opendsa-server.cs.vt.edu/ODSA/Books/CS3/html/Huffman.html
- https://dl.acm.org/doi/fullHtml/10.1145/3342555