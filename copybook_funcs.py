"""مولّد تلقائياً — مكتبة copybook لـ APL.

مكتبة copybook للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية copybook، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COPYBOOK_FUNCS = {
    "كوبيبوك_فيلد_جمّع_فيلد_جمّع": "copybook.field_group.FieldGroup",
    "كوبيبوك_فيلد_جمّع_فيلد_جمّع_جلب_إجمالي_طول": "copybook.field_group.FieldGroup.get_total_length",
    "كوبيبوك_فيلد_جمّع_فيلد_جمّع_جلب_تشيلد_حسب_اسم": "copybook.field_group.FieldGroup.get_child_by_name",
    "كوبيبوك_فيلد_جمّع_فيلد_جمّع_سطّح": "copybook.field_group.FieldGroup.flatten",
    "كوبيبوك_فيلد_جمّع_فيلد_جمّع_كالكولات_بوسيتيونس": "copybook.field_group.FieldGroup.calculate_positions",
    "كوبيبوك_فيلد_فيلد": "copybook.field.Field",
    "كوبيبوك_فيلد_فيلد_بارس": "copybook.field.Field.parse",
    "كوبيبوك_فيلد_فيلد_جلب_إجمالي_طول": "copybook.field.Field.get_total_length",
    "كوبيبوك_كوبيبوك_بارس_ملف": "copybook.copybook.parse_file",
    "كوبيبوك_كوبيبوك_بارس_نص": "copybook.copybook.parse_string",
    "كوبيبوك_مجرد_فيلد_مجرد_فيلد": "copybook.abstract_field.AbstractField",
    "كوبيبوك_مجرد_فيلد_مجرد_فيلد_جلب_إجمالي_طول": "copybook.abstract_field.AbstractField.get_total_length",
}

COPYBOOK_CONSTS = {
    "كوبيبوك_بارسير_EOF_CHR": "copybook.parser.EOF_CHR",
}

IMPORT_MODULES = ['copybook', 'copybook.abstract_field', 'copybook.copybook', 'copybook.field', 'copybook.field_group', 'copybook.parser']
IMPORT_CHECK = r"(?<![\w.])(?:copybook)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COPYBOOK_HELP = [
    "# copybook - مكتبة copybook للغة APL",
]

_COPYBOOK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _copybook_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COPYBOOK_CONSTS:
        return COPYBOOK_CONSTS[word]
    if word in COPYBOOK_FUNCS:
        return COPYBOOK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COPYBOOK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COPYBOOK_TOKEN.sub(_copybook_replace, text)
