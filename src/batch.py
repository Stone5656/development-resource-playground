"""整数バッチを集計する。"""

from calculator import cap_at_zero


def item_count(values: list[int]) -> int:
    """入力の件数を返す。"""
    return len(values)


def capped_total(values: list[int]) -> int:
    """入力リストの合計を計算し、負の値の場合は0に制限する。"""
    if not values:
        return 0
    total = sum(values)
    return cap_at_zero(total)
