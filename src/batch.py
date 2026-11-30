"""整数バッチを集計する。"""

from calculator import add


def item_count(values: list[int]) -> int:
    """入力の件数を返す。"""
    return len(values)


def sum_values(values: list[int]) -> int:
    """整数値の合計を計算する。値は共有されたcalculator.addヘルパーを使用して累積されます。空のリストは0を返します。"""
    if not values:
        return 0
    total = 0
    for value in values:
        total = add(total, value)
    return total
