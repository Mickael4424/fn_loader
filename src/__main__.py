import argparse
from pathlib import Path
from src.file_loader import load_function_definitions

DEFAULT_FUNCTIONS = "data/input/functions_definition.json"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="fn_loader")
    parser.add_argument('--functions_definition', default=DEFAULT_FUNCTIONS)
    parser.add_argument('--verbose', action='store_true')
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    if not Path(args.functions_definition).exists():
        print(f"Error: file not found: {args.functions_definition}")
        return

    functions = load_function_definitions(args.functions_definition)

    print(f"✓ Loaded {len(functions)} functions")

    if args.verbose:
        for fn in functions:
            params = ", ".join(
                f"{k}: {v.type}"
                for k, v in fn.parameters.items()
            )
            print(f"- {fn.name}({params}) -> {fn.returns.type}")


if __name__ == "__main__":
    main()
