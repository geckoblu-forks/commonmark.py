#!/usr/bin/env python3

import argparse
import sys

import commonmark
from commonmark import argparsext
from commonmark import Parser
from commonmark import HtmlRenderer


def configure_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Process Markdown according to " "the CommonMark specification."
    )

    # parser.add_argument(
    #     "infile",
    #     nargs="?",
    #     type=argparse.FileType("r"),
    #     default=sys.stdin,
    #     help="Input Markdown file to parse, defaults to STDIN",
    # )

    parser.add_argument(
        "input_filename",
        metavar="INPUT_FILENAME",
        type=argparsext.FileType("r", extension="md"),
        help="input Markdown (md) file to convert. ['-' for STDIN']",
    )

    parser.add_argument(
        "-o",
        metavar="OUTPUT_FILENAME",
        nargs="?",
        type=argparsext.FileType("w", extension="html,json"),
        default="-",
        help="output HTML/JSON file. [defaults to STDOUT]",
    )

    parser.add_argument("-a", action="store_true", help="Print formatted AST")

    parser.add_argument("-aj", action="store_true", help="Output JSON AST")

    return parser


def main():

    parser = configure_parser()
    args = parser.parse_args()
    parser = Parser()

    o = args.o

    if hasattr(args.input_filename, "read") and callable(args.input_filename.read):
        # It has a callable read() method, so treat it as a file-like object
        data = args.input_filename.read()
    else:
        with open(args.input_filename, "r", encoding="utf-8") as f:
            data = f.read()

    ast = parser.parse(data)

    if not args.a and not args.aj:
        renderer = HtmlRenderer()
        if hasattr(args.o, "write") and callable(args.o.write):
            # It has a callable write() method, so treat it as a file-like object
            args.o.write(renderer.render(ast))
        else:
            with open(args.o, "w", encoding="utf-8") as f:
                f.write(renderer.render(ast))
        sys.exit()

    if args.a:
        # print ast
        commonmark.dumpAST(ast)
        sys.exit()

    # o.write(ast.to_JSON())
    o.write(commonmark.dumpJSON(ast))
    sys.exit()


if __name__ == "__main__":
    main()
