"""مولّد تلقائياً — مكتبة bpx لـ APL.

مكتبة bpx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bpx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BPX_FUNCS = {
    "بكس_أساس_يكسترا_موديل_يكسترا_أساس_موديل": "bpx.base_extra_model.ExtraBaseModel",
    "بكس_بارسيرس_بارس_بكس_ملف": "bpx.parsers.parse_bpx_file",
    "بكس_بارسيرس_بارس_بكس_نص": "bpx.parsers.parse_bpx_str",
    "بكس_بارسيرس_بارس_بكس_وبج": "bpx.parsers.parse_bpx_obj",
    "بكس_ستشيما_BPX": "bpx.schema.BPX",
    "بكس_ستشيما_باراميتيريساتيون": "bpx.schema.Parameterisation",
    "بكس_ستشيما_باراميتيريساتيون_SPM": "bpx.schema.ParameterisationSPM",
    "بكس_ستشيما_باراميتيريساتيون_بارتيال": "bpx.schema.ParameterisationPartial",
    "بكس_ستشيما_بارتيكل": "bpx.schema.Particle",
    "بكس_ستشيما_ثيرمال_حالة": "bpx.schema.ThermalState",
    "بكس_ستشيما_حالة": "bpx.schema.State",
    "بكس_ستشيما_ديجراداتيون": "bpx.schema.Degradation",
    "بكس_ستشيما_سيل": "bpx.schema.Cell",
    "بكس_ستشيما_كونتاكت": "bpx.schema.Contact",
    "بكس_ستشيما_كونتاكت_أساس": "bpx.schema.ContactBase",
    "بكس_ستشيما_هيدير": "bpx.schema.Header",
    "بكس_ستشيما_وتيلس_BPX_ستشيما_خطأ": "bpx.schema_utils.BPXSchemaError",
    "بكس_ستشيما_وتيلس_جلب_ماتيريالس_ين_يليكترود": "bpx.schema_utils.get_materials_in_electrode",
    "بكس_ستشيما_وتيلس_فاليدات_سيكتيون_اجينست_يليكتروديس": "bpx.schema_utils.validate_section_against_electrodes",
    "بكس_ستشيما_وسير_ديفينيد": "bpx.schema.UserDefined",
    "بكس_ستشيما_وسير_ديفينيد_فاليدات": "bpx.schema.UserDefined.validate",
    "بكس_ستشيما_يكسبيريمينت": "bpx.schema.Experiment",
    "بكس_ستشيما_يليكترود": "bpx.schema.Electrode",
    "بكس_ستشيما_يليكترود_بلينديد": "bpx.schema.ElectrodeBlended",
    "بكس_ستشيما_يليكترود_بلينديد_SPM": "bpx.schema.ElectrodeBlendedSPM",
    "بكس_ستشيما_يليكترود_سينجل": "bpx.schema.ElectrodeSingle",
    "بكس_ستشيما_يليكترود_سينجل_SPM": "bpx.schema.ElectrodeSingleSPM",
    "بكس_ستشيما_يليكتروليت": "bpx.schema.Electrolyte",
    "بكس_ستشيما_ينيتيال_كونديتيونس": "bpx.schema.InitialConditions",
    "بكس_فاليداتورس_تشيك_ستو_ليميتس": "bpx.validators.check_sto_limits",
    "بكس_فونكتيون_فونكتيون": "bpx.function.Function",
    "بكس_فونكتيون_فونكتيون_إلى_بيثون_فونكتيون": "bpx.function.Function.to_python_function",
    "بكس_فونكتيون_فونكتيون_فاليدات": "bpx.function.Function.validate",
    "بكس_وتيليتيس_جلب_يليكترود_ستويتشيوميتريس": "bpx.utilities.get_electrode_stoichiometries",
    "بكس_وتيليتيس_جلب_يليكترود_كونسينتراتيونس": "bpx.utilities.get_electrode_concentrations",
    "بكس_يكسبريسيون_بارسير_يكسبريسيون_بارسير": "bpx.expression_parser.ExpressionParser",
    "بكس_يكسبريسيون_بارسير_يكسبريسيون_بارسير_بارس_نص": "bpx.expression_parser.ExpressionParser.parse_string",
    "بكس_يكسبريسيون_بارسير_يكسبريسيون_بارسير_بوش_أول": "bpx.expression_parser.ExpressionParser.push_first",
    "بكس_يكسبريسيون_بارسير_يكسبريسيون_بارسير_بوش_وناري_ناقص": "bpx.expression_parser.ExpressionParser.push_unary_minus",
    "بكس_ينتيربولاتيد_تابل_ينتيربولاتيد_تابل": "bpx.interpolated_table.InterpolatedTable",
    "بكس_ينتيربولاتيد_تابل_ينتيربولاتيد_تابل_سام_طول": "bpx.interpolated_table.InterpolatedTable.same_length",
}

BPX_CONSTS = {
    "بكس_فونكتيون_TYPE_تشيكينج": "bpx.function.TYPE_CHECKING",
}

IMPORT_MODULES = ['bpx', 'bpx.base_extra_model', 'bpx.expression_parser', 'bpx.function', 'bpx.interpolated_table', 'bpx.parsers', 'bpx.schema', 'bpx.schema_utils', 'bpx.utilities', 'bpx.validators']
IMPORT_CHECK = r"(?<![\w.])(?:bpx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BPX_HELP = [
    "# bpx - مكتبة bpx للغة APL",
]

_BPX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bpx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BPX_CONSTS:
        return BPX_CONSTS[word]
    if word in BPX_FUNCS:
        return BPX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BPX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BPX_TOKEN.sub(_bpx_replace, text)
