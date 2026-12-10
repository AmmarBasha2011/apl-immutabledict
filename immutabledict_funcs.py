"""مولّد تلقائياً — مكتبة immutabledict لـ APL.

مكتبة immutabledict للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية immutabledict، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IMMUTABLEDICT_FUNCS = {
    "يموتابليديكت_يموتابل_ورديريد_قاموس": "immutabledict.ImmutableOrderedDict",
    "يموتابليديكت_يموتابليديكت": "immutabledict.immutabledict",
    "يموتابليديكت_يموتابليديكت_احذف": "immutabledict.immutabledict.delete",
    "يموتابليديكت_يموتابليديكت_انسخ": "immutabledict.immutabledict.copy",
    "يموتابليديكت_يموتابليديكت_تجاهل": "immutabledict.immutabledict.discard",
    "يموتابليديكت_يموتابليديكت_حدّث": "immutabledict.immutabledict.update",
    "يموتابليديكت_يموتابليديكت_ضبط": "immutabledict.immutabledict.set",
    "يموتابليديكت_يموتابليديكت_عناصر": "immutabledict.immutabledict.items",
    "يموتابليديكت_يموتابليديكت_فرومكيس": "immutabledict.immutabledict.fromkeys",
    "يموتابليديكت_يموتابليديكت_قيم": "immutabledict.immutabledict.values",
    "يموتابليديكت_يموتابليديكت_مفاتيح": "immutabledict.immutabledict.keys",
}

IMMUTABLEDICT_CONSTS = {
}

IMPORT_MODULES = ['immutabledict']
IMPORT_CHECK = r"(?<![\w.])(?:immutabledict)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IMMUTABLEDICT_HELP = [
    "# immutabledict - مكتبة immutabledict للغة APL",
]

_IMMUTABLEDICT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _immutabledict_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IMMUTABLEDICT_CONSTS:
        return IMMUTABLEDICT_CONSTS[word]
    if word in IMMUTABLEDICT_FUNCS:
        return IMMUTABLEDICT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IMMUTABLEDICT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IMMUTABLEDICT_TOKEN.sub(_immutabledict_replace, text)
