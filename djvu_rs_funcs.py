"""مولّد تلقائياً — مكتبة djvu_rs لـ APL.

مكتبة djvu_rs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية djvu_rs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJVU_RS_FUNCS = {
    "دجفو_رس_باج_فهرس_خطأ": "djvu_rs.PageIndexError",
    "دجفو_رس_خطأ": "djvu_rs.Error",
    "دجفو_رس_ديكود_خطأ": "djvu_rs.DecodeError",
    "دجفو_رس_يديت_خطأ": "djvu_rs.EditError",
    "دجفو_رس_يكسبورت_خطأ": "djvu_rs.ExportError",
    "دجفو_رس_يو_خطأ": "djvu_rs.IoError",
}

DJVU_RS_CONSTS = {
}

IMPORT_MODULES = ['djvu_rs']
IMPORT_CHECK = r"(?<![\w.])(?:djvu_rs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJVU_RS_HELP = [
    "# djvu_rs - مكتبة djvu_rs للغة APL",
]

_DJVU_RS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _djvu_rs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJVU_RS_CONSTS:
        return DJVU_RS_CONSTS[word]
    if word in DJVU_RS_FUNCS:
        return DJVU_RS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJVU_RS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJVU_RS_TOKEN.sub(_djvu_rs_replace, text)
