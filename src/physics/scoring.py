def stability_score(static_margin):
    """
    1 - 2 caliber ideal
    """

    if static_margin < 0:
        return 0.0

    if 1.0 <= static_margin <= 2.0:
        return 1.0

    if static_margin < 1.0:
        return static_margin  # 0-1 arası normalize

    if static_margin > 2.0:
        return max(0.0, 3.0 - static_margin) / 1.0  # düşür

    return 0.5


def drag_score(cd):
    """
    düşük drag daha iyi
    """
    return 1.0 / (1.0 + cd * 100)


def combined_score(static_margin, cd):
    s_score = stability_score(static_margin)
    d_score = drag_score(cd)

    return 0.7 * s_score + 0.3 * d_score