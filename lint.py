#!/usr/bin/env python3
"""Simple linting script using pylint."""

import subprocess
import sys


def main():
    """Run pylint on the project."""
    print("Running pylint...")

    try:
        result = subprocess.run(
            ["pylint", "*.py", "engine/"],
            capture_output=True,
            text=True,
            check=False
        )

        if result.returncode == 0:
            print("✅ Pylint passed!")
            sys.exit(0)
        else:
            print("❌ Pylint found issues:")
            print(result.stdout)
            if result.stderr:
                print("STDERR:", result.stderr)
            sys.exit(1)

    except FileNotFoundError:
        print("❌ Pylint not found. Please install it with: pip install pylint")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error running pylint: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
