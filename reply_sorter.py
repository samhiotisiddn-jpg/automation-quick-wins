#!/usr/bin/env python3
"""Review exported .eml messages; never contacts Gmail or exposes identities."""
import sys
from review_tools import main
if __name__ == "__main__":
    if len(sys.argv)<2 or any(not arg.lower().endswith(".eml") for arg in sys.argv[1:]):
        print("Usage: python3 reply_sorter.py message.eml [more.eml ...]",file=sys.stderr)
        print("Do not supply passwords or account credentials.",file=sys.stderr)
        sys.exit(2)
    sys.exit(main(["email",*sys.argv[1:]]))
