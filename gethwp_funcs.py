"""مولّد تلقائياً — مكتبة gethwp لـ APL.

مكتبة gethwp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gethwp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GETHWP_FUNCS = {
    "جيثوب_اقرأ_سيكتيون": "gethwp.read_section",
    "جيثوب_اقرأ_هوب": "gethwp.read_hwp",
    "جيثوب_اقرأ_هوبكس": "gethwp.read_hwpx",
    "جيثوب_تشانج_كلمة": "gethwp.change_word",
    "جيثوب_جلب_سيكتيون_يدس": "gethwp.get_section_ids",
    "جيثوب_جلب_كومبريسيون_علم": "gethwp.get_compression_flag",
    "جيثوب_فاليدات_هوب_ملف": "gethwp.validate_hwp_file",
    "جيثوب_يكستراكت_نص": "gethwp.extract_text",
}

GETHWP_CONSTS = {
}

IMPORT_MODULES = ['gethwp']
IMPORT_CHECK = r"(?<![\w.])(?:gethwp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GETHWP_HELP = [
    "# gethwp - مكتبة gethwp للغة APL",
]

_GETHWP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gethwp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GETHWP_CONSTS:
        return GETHWP_CONSTS[word]
    if word in GETHWP_FUNCS:
        return GETHWP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GETHWP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GETHWP_TOKEN.sub(_gethwp_replace, text)
