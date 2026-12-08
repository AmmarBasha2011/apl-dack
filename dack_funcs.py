"""مولّد تلقائياً — مكتبة dack لـ APL.

مكتبة dack للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dack، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DACK_FUNCS = {
    "داك_إلى_بيديكت": "dack.to_pydict",
    "داك_حمّل": "dack.load",
    "داك_ساف": "dack.save",
    "داك_سافيباتش": "dack.savebatch",
    "داك_سافيس": "dack.saveas",
    "داك_سافيفيل": "dack.savefile",
    "داك_فروم_بيديكت": "dack.from_pydict",
    "داك_لودباتش": "dack.loadbatch",
    "داك_لودفروم": "dack.loadfrom",
    "داك_لودفيل": "dack.loadfile",
}

DACK_CONSTS = {
    "داك_DIR_موديديفاولت": "dack.DIR_MODEDEFAULT",
    "داك_FILE_موديديفاولت": "dack.FILE_MODEDEFAULT",
    "داك_يكستديفاولت": "dack.EXTDEFAULT",
}

IMPORT_MODULES = ['dack']
IMPORT_CHECK = r"(?<![\w.])(?:dack)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DACK_HELP = [
    "# dack - مكتبة dack للغة APL",
]

_DACK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dack_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DACK_CONSTS:
        return DACK_CONSTS[word]
    if word in DACK_FUNCS:
        return DACK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DACK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DACK_TOKEN.sub(_dack_replace, text)
