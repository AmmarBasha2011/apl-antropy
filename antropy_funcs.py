"""مولّد تلقائياً — مكتبة antropy لـ APL.

مكتبة antropy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية antropy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANTROPY_FUNCS = {
    "انتروبي_فراكتال_بيتروسيان_فد": "antropy.fractal.petrosian_fd",
    "انتروبي_فراكتال_ديترينديد_فلوكتواتيون": "antropy.fractal.detrended_fluctuation",
    "انتروبي_فراكتال_كاتز_فد": "antropy.fractal.katz_fd",
    "انتروبي_فراكتال_هيجوتشي_فد": "antropy.fractal.higuchi_fd",
    "انتروبي_ينتروبي_اب_ينتروبي": "antropy.entropy.app_entropy",
    "انتروبي_ينتروبي_بيرم_ينتروبي": "antropy.entropy.perm_entropy",
    "انتروبي_ينتروبي_سبيكترال_ينتروبي": "antropy.entropy.spectral_entropy",
    "انتروبي_ينتروبي_سفد_ينتروبي": "antropy.entropy.svd_entropy",
    "انتروبي_ينتروبي_عينة_ينتروبي": "antropy.entropy.sample_entropy",
    "انتروبي_ينتروبي_لزيف_كومبليكسيتي": "antropy.entropy.lziv_complexity",
    "انتروبي_ينتروبي_نوم_زيروكروس": "antropy.entropy.num_zerocross",
    "انتروبي_ينتروبي_هجورث_بارامس": "antropy.entropy.hjorth_params",
}

ANTROPY_CONSTS = {
}

IMPORT_MODULES = ['antropy', 'antropy.entropy', 'antropy.fractal']
IMPORT_CHECK = r"(?<![\w.])(?:antropy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANTROPY_HELP = [
    "# antropy - مكتبة antropy للغة APL",
]

_ANTROPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _antropy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANTROPY_CONSTS:
        return ANTROPY_CONSTS[word]
    if word in ANTROPY_FUNCS:
        return ANTROPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANTROPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANTROPY_TOKEN.sub(_antropy_replace, text)
