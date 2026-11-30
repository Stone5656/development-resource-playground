"""整数バッチを集計する。"""


def item_count(values: list[int]) -> int:
    """入力の件数を返す。"""
    return len(values)


def sum_values(values: list[int]) -> int:
    """検証用に単純加算する。"""
    return sum(values)
