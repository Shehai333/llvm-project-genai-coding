#!/usr/bin/env python3

import importlib.util
import pathlib
import unittest

SCRIPT_PATH = pathlib.Path(__file__).with_name("build-libc-list.py")
SPEC = importlib.util.spec_from_file_location("build_libc_list", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class ParseDefinedFunctionsTest(unittest.TestCase):
    def test_extracts_func_and_ifunc_and_strips_version(self):
        lines = [
            "  35: 0000000000000000   123 FUNC    GLOBAL DEFAULT   13 memcpy@@GLIBC_2.14",
            "  48: 0000000000000000    96 IFUNC   WEAK   DEFAULT   13 strchr@GLIBC_2.2.5",
            "  52: 0000000000000000   100 FUNC    LOCAL  DEFAULT   13 ignored_local",
            "  66: 0000000000000000     0 FUNC    GLOBAL DEFAULT  UND ignored_undefined",
            "  81: 0000000000000000    48 OBJECT  GLOBAL DEFAULT   13 ignored_object",
        ]

        self.assertEqual(
            MODULE.parse_defined_functions(lines),
            ["memcpy", "strchr"],
        )

    def test_ignores_non_symbol_lines(self):
        lines = [
            "Symbol table '.dynsym' contains 76 entries:",
            "Num:    Value          Size Type    Bind   Vis      Ndx Name",
            "",
        ]

        self.assertEqual(MODULE.parse_defined_functions(lines), [])


if __name__ == "__main__":
    unittest.main()
