import argparse
import sys

from .translator import ReglishError, translate


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="reglish",
        description="Rule-based English to Reglish translator",
    )
    parser.add_argument("input", nargs="?", help="input file (default: stdin)")
    parser.add_argument("-o", "--output", help="output file (default: stdout)")
    args = parser.parse_args(argv)

    try:
        if args.input:
            with open(args.input, encoding="utf-8") as source:
                text = source.read()
        else:
            text = sys.stdin.read()

        result = translate(text)

        if args.output:
            with open(args.output, "w", encoding="utf-8") as target:
                target.write(result)
        else:
            sys.stdout.write(result)
    except (OSError, ReglishError) as error:
        print(f"reglish: {error}", file=sys.stderr)
        return 1

    return 0
