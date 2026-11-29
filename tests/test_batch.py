"""既存のバッチ契約を確認する。"""

import unittest

from batch import item_count


class BatchTests(unittest.TestCase):
    """件数集計の振る舞いを確認する。"""

    def test_item_count(self) -> None:
        self.assertEqual(item_count([2, -3, 0]), 3)
