"""Generate HTML, manifest and file map. Usage: python3 scripts/build_html.py [--check]"""
import sys
sys.dont_write_bytecode = True
from archive_builder import main

if __name__ == '__main__':
    raise SystemExit(main())
