"""加算関数の公開契約を検証する。"""

import unittest

from calculator import add


class AddTests(unittest.TestCase):
    """加算の代表的な整数入力を確認する。"""

    def test_positive_integers(self) -> None:
        self.assertEqual(add(2, 3), 5)

    def test_negative_integers(self) -> None:
        self.assertEqual(add(-4, -7), -11)

    def test_mixed_sign_integers(self) -> None:
        self.assertEqual(add(-4, 7), 3)

    def test_zero(self) -> None:
        self.assertEqual(add(0, 9), 9)

    def test_large_integer_boundary(self) -> None:
        self.assertEqual(add(2**63 - 1, 1), 2**63)
