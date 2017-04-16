import unittest

from ctree.c.nodes import *
from ctree.c.types import *


class TestVarDecls(unittest.TestCase):
    def _check(self, tree, expected):
        actual = str(tree)
        self.assertEqual(actual, expected)

    def test_simple_unbraced_block(self):
        blk = UnbracedBlock([Assign(SymbolRef('x'), Constant(0))])
        self._check(blk, "\n    x = 0;\n")

    def test_multiline_unbraced_block(self):
        blk = UnbracedBlock(
            [
                Assign(SymbolRef('x'), Constant(0)),
                Assign(SymbolRef('y'), Constant(9)),
            ]
        )
        self._check(blk, "\n    x = 0;\n    y = 9;\n")
