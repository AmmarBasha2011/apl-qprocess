"""مولّد تلقائياً — مكتبة qprocess لـ APL.

مكتبة qprocess للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية qprocess، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QPROCESS_FUNCS = {
    "قبروسيس_جاوسيان_تشيكير_جاوسيان": "qprocess.gaussian.checker_gaussian",
    "قبروسيس_جاوسيان_تشيكير_جوب": "qprocess.gaussian.checker_job",
    "قبروسيس_جاوسيان_تشيكير_نورمالتيرميناتيون": "qprocess.gaussian.checker_normaltermination",
    "قبروسيس_جاوسيان_ستاندارد_ورينتاتيون": "qprocess.gaussian.standard_orientation",
    "قبروسيس_جاوسيان_فونكتيون_كوليكتور": "qprocess.gaussian.function_collector",
    "قبروسيس_جاوسيان_كبو_كوليكتور": "qprocess.gaussian.cpu_collector",
    "قبروسيس_جاوسيان_كوليكتور_تاريخ_نورمال_تيرميناتيون": "qprocess.gaussian.collector_DateNormalTermination",
    "قبروسيس_جاوسيان_كوليكتور_جوب": "qprocess.gaussian.collector_job",
    "قبروسيس_جاوسيان_كوليكتور_جيوم": "qprocess.gaussian.collector_geom",
    "قبروسيس_جاوسيان_كوليكتور_ديسكتانك_ماتريكس": "qprocess.gaussian.collector_disctance_matrix",
    "قبروسيس_جاوسيان_كوليكتور_يس": "qprocess.gaussian.collector_es",
    "قبروسيس_مرك_تشيكير_جوب": "qprocess.mrcc.checker_job",
    "قبروسيس_مرك_تشيكير_مرك": "qprocess.mrcc.checker_mrcc",
    "قبروسيس_مرك_تشيكير_نورمالتيرميناتيون": "qprocess.mrcc.checker_normaltermination",
    "قبروسيس_مرك_كوليكتور_تاريخ_نورمال_تيرميناتيون": "qprocess.mrcc.collector_DateNormalTermination",
    "قبروسيس_مرك_كوليكتور_جوب": "qprocess.mrcc.collector_job",
    "قبروسيس_مرك_كوليكتور_جيوم": "qprocess.mrcc.collector_geom",
    "قبروسيس_مرك_كوليكتور_وسك_طول": "qprocess.mrcc.collector_osc_length",
    "قبروسيس_مرك_كوليكتور_يس": "qprocess.mrcc.collector_es",
}

QPROCESS_CONSTS = {
}

IMPORT_MODULES = ['qprocess', 'qprocess.gaussian', 'qprocess.mrcc']
IMPORT_CHECK = r"(?<![\w.])(?:qprocess)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QPROCESS_HELP = [
    "# qprocess - مكتبة qprocess للغة APL",
]

_QPROCESS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qprocess_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QPROCESS_CONSTS:
        return QPROCESS_CONSTS[word]
    if word in QPROCESS_FUNCS:
        return QPROCESS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QPROCESS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QPROCESS_TOKEN.sub(_qprocess_replace, text)
