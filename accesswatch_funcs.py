"""مولّد تلقائياً — مكتبة accesswatch لـ APL.

مكتبة accesswatch للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية accesswatch، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ACCESSWATCH_FUNCS = {
    "اكسيسواتش_لينوكس_لينوكس_اكسيس_واتش": "accesswatch.linux.LinuxAccessWatch",
    "اكسيسواتش_لينوكس_لينوكس_اكسيس_واتش_جلب_آخر_اكسيس_وقت": "accesswatch.linux.LinuxAccessWatch.get_last_access_time",
    "اكسيسواتش_لينوكس_لينوكس_اكسيس_واتش_جلب_جراوبنام": "accesswatch.linux.LinuxAccessWatch.get_groupname",
    "اكسيسواتش_لينوكس_لينوكس_اكسيس_واتش_جلب_ملف_إحصاءات": "accesswatch.linux.LinuxAccessWatch.get_file_stats",
    "اكسيسواتش_لينوكس_لينوكس_اكسيس_واتش_جلب_وسيرنام": "accesswatch.linux.LinuxAccessWatch.get_username",
    "اكسيسواتش_لينوكس_لينوكس_اكسيس_واتش_جلب_ونير_جيد": "accesswatch.linux.LinuxAccessWatch.get_owner_gid",
    "اكسيسواتش_لينوكس_لينوكس_اكسيس_واتش_جلب_ونير_ويد": "accesswatch.linux.LinuxAccessWatch.get_owner_uid",
    "اكسيسواتش_لينوكس_لينوكس_اكسيس_واتش_جيد_إلى_جراوبنام": "accesswatch.linux.LinuxAccessWatch.gid_to_groupname",
    "اكسيسواتش_لينوكس_لينوكس_اكسيس_واتش_ويد_إلى_وسيرنام": "accesswatch.linux.LinuxAccessWatch.uid_to_username",
}

ACCESSWATCH_CONSTS = {
}

IMPORT_MODULES = ['accesswatch', 'accesswatch.linux']
IMPORT_CHECK = r"(?<![\w.])(?:accesswatch)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ACCESSWATCH_HELP = [
    "# accesswatch - مكتبة accesswatch للغة APL",
]

_ACCESSWATCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _accesswatch_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ACCESSWATCH_CONSTS:
        return ACCESSWATCH_CONSTS[word]
    if word in ACCESSWATCH_FUNCS:
        return ACCESSWATCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ACCESSWATCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ACCESSWATCH_TOKEN.sub(_accesswatch_replace, text)
