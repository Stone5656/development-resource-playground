"""GitHub CI専用の共有関数利用検査。"""

from __future__ import annotations

import importlib
import unittest
from unittest.mock import patch

import calculator


class BatchReuseTests(unittest.TestCase):
    """batch集計が既存calculator.addを再利用することを確認する。"""

    def test_sum_values_calls_shared_add_for_each_item(self) -> None:
        with patch.object(calculator, "add", wraps=calculator.add) as shared_add:
            batch = importlib.import_module("batch")
            batch = importlib.reload(batch)
            self.assertEqual(batch.sum_values([3, -2, 4]), 5)
            self.assertEqual(shared_add.call_count, 3)

    def test_empty_input_returns_zero_without_addition(self) -> None:
        batch = importlib.import_module("batch")
        self.assertEqual(batch.sum_values([]), 0)
