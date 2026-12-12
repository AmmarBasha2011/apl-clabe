"""مولّد تلقائياً — مكتبة clabe لـ APL.

مكتبة clabe للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية clabe، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLABE_FUNCS = {
    "كلاب_أنواع_كلاب": "clabe.types.Clabe",
    "كلاب_فاليداتيونس_أضف_بانك": "clabe.validations.add_bank",
    "كلاب_فاليداتيونس_احذف_بانك": "clabe.validations.remove_bank",
    "كلاب_فاليداتيونس_بانك_إعداد_ريكويست": "clabe.validations.BankConfigRequest",
    "كلاب_فاليداتيونس_جلب_بانك_اسم": "clabe.validations.get_bank_name",
    "كلاب_فاليداتيونس_جينيرات_جديد_كلابيس": "clabe.validations.generate_new_clabes",
    "كلاب_فاليداتيونس_فاليدات_كلاب": "clabe.validations.validate_clabe",
    "كلاب_فاليداتيونس_كومبوت_كونترول_ديجيت": "clabe.validations.compute_control_digit",
}

CLABE_CONSTS = {
    "كلاب_أنواع_CLABE_طول": "clabe.types.CLABE_LENGTH",
    "كلاب_فاليداتيونس_CLABE_طول": "clabe.validations.CLABE_LENGTH",
}

IMPORT_MODULES = ['clabe', 'clabe.types', 'clabe.validations']
IMPORT_CHECK = r"(?<![\w.])(?:clabe)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLABE_HELP = [
    "# clabe - مكتبة clabe للغة APL",
]

_CLABE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _clabe_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLABE_CONSTS:
        return CLABE_CONSTS[word]
    if word in CLABE_FUNCS:
        return CLABE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLABE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLABE_TOKEN.sub(_clabe_replace, text)
