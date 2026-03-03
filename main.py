"""
pylint_playground.py

Intentionally "messy" code to generate a variety of pylint messages.
Run:
    python -m pylint pylint_playground.py
"""

import os
import sys
import json  # unused import on purpose
from typing import Any, Dict, List, Optional


CONSTANTvalue = 123  # bad constant naming (convention)


def Calc(x, y, z=[]) -> int:  # bad function name; dangerous mutable default
    """A function with multiple issues."""
    sum = 0  # redefined-builtin
    for i in range(x):
        sum += i

    if y:
        try:
            # This can raise in multiple ways; broad except is intentional.
            return int(sum / y) + z[0]
        except Exception:  # broad-exception-caught
            return -1
    return sum


class data_processor:  # bad class name (should be PascalCase)
    def __init__(self, Name: str, items: List[int]):
        self.Name = Name  # attribute naming
        self.items = items

    def Process(self, limit: int, flag: bool, mode: str, extra: Optional[str] = None, retries: int = 0) -> Dict[str, Any]:
        """Too many args + too many branches."""
        results: Dict[str, Any] = {}

        if limit < 0:
            results["error"] = "negative limit"
        elif limit == 0:
            results["warning"] = "zero limit"
        else:
            results["ok"] = True

        if flag and mode == "fast":
            results["mode"] = "fast"
        elif flag and mode == "slow":
            results["mode"] = "slow"
        elif not flag and mode == "fast":
            results["mode"] = "fast-no-flag"
        else:
            results["mode"] = "default"

        # Unused variable
        tmp_value = 42  # unused-variable

        # Potentially confusing logic for complexity warnings
        count = 0
        for n in self.items:
            if n % 2 == 0:
                count += 1
            else:
                count -= 1

        if retries > 0:
            for _ in range(retries):
                if extra and len(extra) > 3:
                    results["extra"] = extra.upper()
                else:
                    results["extra"] = extra

        results["count"] = count
        return results


def read_file(path: str) -> str:
    """Function likely to trigger warnings (no encoding, broad exception, etc.)."""
    try:
        with open(path, "r") as f:  # unspecified-encoding
            return f.read()
    except OSError:
        return ""


def main():
    """Entry point with a few more lintable patterns."""
    dp = data_processor("Alice", [1, 2, 3, 4, 5])
    print(dp.Process(10, True, "fast", extra="abc", retries=2))

    # This will likely fail on most machines, but that's fine; we want lint signals.
    content = read_file("does_not_exist.txt")
    if content:
        print(content[:20])

    # Intentional shadowing / unused
    sys = "not the sys module anymore"  # redefined-outer-name / redefined-builtin-ish patterns
    os = 5  # redefined-outer-name
    print(sys, os)

    # Call Calc with the problematic default list
    print(Calc(5, 2))


if __name__ == "__main__":
    main()