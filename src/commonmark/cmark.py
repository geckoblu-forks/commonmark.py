#!/usr/bin/env python3

import argparse
import sys

import commonmark
from commonmark import Parser
from commonmark import HtmlRenderer


def configure_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Process Markdown according to " "the CommonMark specification."
    )

    parser.add_argument(
        "infile",
        nargs="?",
        type=argparse.FileType("r"),
        default=sys.stdin,
        help="Input Markdown file to parse, defaults to STDIN",
    )

    parser.add_argument(
        "-o",
        nargs="?",
        type=argparse.FileType("w"),
        default=sys.stdout,
        help="Output HTML/JSON file, defaults to STDOUT",
    )

    parser.add_argument("-a", action="store_true", help="Print formatted AST")

    parser.add_argument("-aj", action="store_true", help="Output JSON AST")

    return parser


def main():

    print(sys.path)
    for key in sys.modules.keys():
        print(key)

    parser = configure_parser()
    args = parser.parse_args()
    parser = Parser()

    f = args.infile
    o = args.o

    # lines = []
    # for line in f:
    #     lines.append(line)
    # data = "".join(lines)

    data = f.read()

    ast = parser.parse(data)

    if not args.a and not args.aj:
        renderer = HtmlRenderer()
        o.write(renderer.render(ast))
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
