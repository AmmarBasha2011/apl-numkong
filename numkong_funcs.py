"""مولّد تلقائياً — مكتبة numkong لـ APL.

مكتبة numkong للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية numkong، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NUMKONG_FUNCS = {
    "نومكونج_أقصى_سيم_باكيد_ماتريكس": "numkong.MaxSimPackedMatrix",
    "نومكونج_أقصى_سيم_باكيد_ماتريكس_باكيد_حجم": "numkong.MaxSimPackedMatrix.packed_size",
    "نومكونج_باكيد_ماتريكس": "numkong.PackedMatrix",
    "نومكونج_باكيد_ماتريكس_باكيد_حجم": "numkong.PackedMatrix.packed_size",
    "نومكونج_بفلوت_16": "numkong.bfloat16",
    "نومكونج_تينسور": "numkong.Tensor",
    "نومكونج_تينسور_أدنى": "numkong.Tensor.min",
    "نومكونج_تينسور_أقصى": "numkong.Tensor.max",
    "نومكونج_تينسور_ارجماكس": "numkong.Tensor.argmax",
    "نومكونج_تينسور_ارجمين": "numkong.Tensor.argmin",
    "نومكونج_تينسور_استيب": "numkong.Tensor.astype",
    "نومكونج_تينسور_انسخ": "numkong.Tensor.copy",
    "نومكونج_تينسور_ريشاب": "numkong.Tensor.reshape",
    "نومكونج_تينسور_سطّح": "numkong.Tensor.flatten",
    "نومكونج_تينسور_سكويز": "numkong.Tensor.squeeze",
    "نومكونج_تينسور_مجموع": "numkong.Tensor.sum",
    "نومكونج_تينسور_مومينتس": "numkong.Tensor.moments",
    "نومكونج_تينسور_مينماكس": "numkong.Tensor.minmax",
    "نومكونج_تينسور_نورم": "numkong.Tensor.norm",
    "نومكونج_عشري_16": "numkong.float16",
    "نومكونج_عشري_6_ي_2_م_3": "numkong.float6_e2m3",
    "نومكونج_عشري_6_ي_3_م_2": "numkong.float6_e3m2",
    "نومكونج_عشري_8_ي_4_م_3": "numkong.float8_e4m3",
    "نومكونج_عشري_8_ي_5_م_2": "numkong.float8_e5m2",
    "نومكونج_ميش_اليجنمينت_نتيجة": "numkong.MeshAlignmentResult",
}

NUMKONG_CONSTS = {
}

IMPORT_MODULES = ['numkong']
IMPORT_CHECK = r"(?<![\w.])(?:numkong)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NUMKONG_HELP = [
    "# numkong - مكتبة numkong للغة APL",
]

_NUMKONG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _numkong_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NUMKONG_CONSTS:
        return NUMKONG_CONSTS[word]
    if word in NUMKONG_FUNCS:
        return NUMKONG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NUMKONG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NUMKONG_TOKEN.sub(_numkong_replace, text)
