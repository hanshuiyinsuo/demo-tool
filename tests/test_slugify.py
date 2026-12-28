"""slugify 的核心行为测试。"""

import pytest

from demo_tool import slugify


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("Quarterly Report 2026 Q4!.xlsx", "quarterly-report-2026-q4.xlsx"),
        ("扫描件 001 最终版(2).PDF", "扫描件-001-最终版-2.pdf"),
        ("___a   b___", "a-b"),
        ("  Multiple   Spaces  ", "multiple-spaces"),
        ("no-extension", "no-extension"),
        ("a.b.c.d", "a-b-c.d"),
    ],
)
def test_slugify_normalises(raw, expected):
    assert slugify(raw) == expected


def test_slugify_respects_max_length():
    assert slugify("abcdefghij", max_length=4) == "abcd"


def test_slugify_never_leaves_trailing_dash_after_truncation():
    long_text = "aaaa-bbbb"
    assert not slugify(long_text, max_length=5).endswith("-")


@pytest.mark.parametrize("raw", ["", "   ", "///", "___"])
def test_slugify_rejects_empty_input(raw):
    with pytest.raises(ValueError):
        slugify(raw)