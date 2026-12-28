"""demo_tool —— 文件名规范化小工具。

把任意标题压成稳定、可排序、跨平台安全的文件名主干。
"""

import re

__all__ = ["slugify", "__version__"]

__version__ = "0.1.0"

# \w 在 Unicode 模式下已包含中文等字符，因此这里只把"非字词字符"当分隔符
_SEPARATORS = re.compile(r"[\W_]+", re.UNICODE)
# 只有"最后一段点 + 1~5 位字母数字"才当扩展名，其余的点仍按分隔符处理
_EXTENSION = re.compile(r"\.([A-Za-z0-9]{1,5})$")


def slugify(text: str, max_length: int = 60) -> str:
    """把文本规范成小写短横线格式的文件名主干。

    >>> slugify("Quarterly Report 2026 Q4!.xlsx")
    'quarterly-report-2026-q4.xlsx'
    >>> slugify("扫描件 001 最终版(2).PDF")
    '扫描件-001-最终版-2.pdf'
    >>> slugify("___a   b___")
    'a-b'

    :raises ValueError: 文本为空或全是分隔符
    """
    if text is None or not text.strip():
        raise ValueError("text must not be empty")

    raw = text.strip()
    match = _EXTENSION.search(raw)
    if match:
        stem, ext = raw[: match.start()], match.group(1).lower()
    else:
        stem, ext = raw, ""

    cleaned = _SEPARATORS.sub("-", stem.lower()).strip("-")
    if not cleaned:
        raise ValueError("text contains no usable characters")

    if max_length > 0:
        cleaned = cleaned[:max_length].rstrip("-")

    return f"{cleaned}.{ext}" if ext else cleaned