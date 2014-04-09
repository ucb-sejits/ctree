import unittest

from ctree.c.nodes import *
from ctree.c.types import *


class TestLists(unittest.TestCase):
    def _check(self, tree, expected):
        actual = str(tree)
        self.assertEqual(actual, expected)

    def test_simple_lists_in_defn(self):
        body = [[SymbolRef('a', Int()), SymbolRef('b', Int())],
                SymbolRef('c', Int())]
        node = FunctionDecl(Ptr(Void()), SymbolRef("fn"), defn=body)
        self._check(node, """void* fn() {
    int a;
    int b;
    int c;
}""")

    def test_nested_lists(self):
        body = [[SymbolRef('a', Int()), [SymbolRef('b', Int())]],
                SymbolRef('c', Int())]
        node = FunctionDecl(Ptr(Void()), SymbolRef("fn"), defn=body)
        self._check(node, """void* fn() {
    int a;
    int b;
    int c;
}""")

    def test_complex_nested_lists(self):
        body = [
            [SymbolRef('a', Int()), [SymbolRef('b', Int())]],
            SymbolRef('c', Int()),
            [
                Assign(SymbolRef('a'), Constant(0)),
                Assign(SymbolRef('b'), Add(Mul(SymbolRef('b'), Constant(3)),
                                           SymbolRef('c'))),
                [
                    For(
                        Assign(SymbolRef('x', Int()), Constant(0)),
                        Lt(SymbolRef('x'), Constant(3)),
                        PostInc(SymbolRef('x')),
                        [
                            Assign(SymbolRef('y', Int()), Constant(9)),
                            [
                                Assign(SymbolRef('z', Int()),
                                       Add(SymbolRef('x'), SymbolRef('y'))),
                                [AddAssign(SymbolRef('z'), Constant(900))]
                            ],
                            FunctionCall(SymbolRef('g'), [SymbolRef('y'),
                                         SymbolRef('z')])
                        ]

                    )
                ]
            ],
            [[[FunctionCall(SymbolRef('foo'), [SymbolRef('bar')])]]]]
        node = FunctionDecl(Ptr(Void()), SymbolRef("fn"), defn=body)
        self._check(node, """void* fn() {
    int a;
    int b;
    int c;
    a = 0;
    b = b * 3 + c;
    for (int x = 0; x < 3; x ++) {
        int y = 9;
        int z = x + y;
        z += 900;
        g(y, z);
    };
    foo(bar);
}""")
