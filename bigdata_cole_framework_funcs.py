"""مولّد تلقائياً — مكتبة bigdata_cole_framework لـ APL.

مكتبة bigdata_cole_framework للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bigdata_cole_framework، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BIGDATA_COLE_FRAMEWORK_FUNCS = {
    "بيجداتا_كول_فراميورك_رقم_الجوريثمس_كول_الجوريثمس": "bigdata_cole_framework.number_algorithms.ColeAlgorithms",
    "بيجداتا_كول_فراميورك_رقم_الجوريثمس_كول_الجوريثمس_جلب_أدنى_رقم": "bigdata_cole_framework.number_algorithms.ColeAlgorithms.get_min_number",
    "بيجداتا_كول_فراميورك_رقم_الجوريثمس_كول_الجوريثمس_جلب_أقصى_رقم": "bigdata_cole_framework.number_algorithms.ColeAlgorithms.get_max_number",
    "بيجداتا_كول_فراميورك_رقم_الجوريثمس_كول_الجوريثمس_جلب_متوسط": "bigdata_cole_framework.number_algorithms.ColeAlgorithms.get_average",
    "بيجداتا_كول_فراميورك_رقم_الجوريثمس_كول_الجوريثمس_جلب_وسيط": "bigdata_cole_framework.number_algorithms.ColeAlgorithms.get_median",
}

BIGDATA_COLE_FRAMEWORK_CONSTS = {
}

IMPORT_MODULES = ['bigdata_cole_framework', 'bigdata_cole_framework.number_algorithms']
IMPORT_CHECK = r"(?<![\w.])(?:bigdata_cole_framework)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BIGDATA_COLE_FRAMEWORK_HELP = [
    "# bigdata_cole_framework - مكتبة bigdata_cole_framework للغة APL",
]

_BIGDATA_COLE_FRAMEWORK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bigdata_cole_framework_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BIGDATA_COLE_FRAMEWORK_CONSTS:
        return BIGDATA_COLE_FRAMEWORK_CONSTS[word]
    if word in BIGDATA_COLE_FRAMEWORK_FUNCS:
        return BIGDATA_COLE_FRAMEWORK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BIGDATA_COLE_FRAMEWORK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BIGDATA_COLE_FRAMEWORK_TOKEN.sub(_bigdata_cole_framework_replace, text)
