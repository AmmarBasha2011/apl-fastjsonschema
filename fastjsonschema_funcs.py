"""مولّد تلقائياً — مكتبة fastjsonschema لـ APL.

مكتبة fastjsonschema للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastjsonschema، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTJSONSCHEMA_FUNCS = {
    "فاستجسونستشيما_جينيراتور_ريبر_افتراضي": "fastjsonschema.generator.repr_default",
    "فاستجسونستشيما_جينيراتور_ريبر_ريجيكس": "fastjsonschema.generator.repr_regex",
    "فاستجسونستشيما_جينيراتور_سيرياليز_ريجيكسيس": "fastjsonschema.generator.serialize_regexes",
    "فاستجسونستشيما_جينيراتور_كود_جينيراتور": "fastjsonschema.generator.CodeGenerator",
    "فاستجسونستشيما_جينيراتور_كود_جينيراتور_إنشاء_فاريابل_مفاتيح": "fastjsonschema.generator.CodeGenerator.create_variable_keys",
    "فاستجسونستشيما_جينيراتور_كود_جينيراتور_إنشاء_فاريابل_هل_قائمة": "fastjsonschema.generator.CodeGenerator.create_variable_is_list",
    "فاستجسونستشيما_جينيراتور_كود_جينيراتور_إنشاء_فاريابل_هل_قاموس": "fastjsonschema.generator.CodeGenerator.create_variable_is_dict",
    "فاستجسونستشيما_جينيراتور_كود_جينيراتور_إنشاء_فاريابل_ويث_طول": "fastjsonschema.generator.CodeGenerator.create_variable_with_length",
    "فاستجسونستشيما_جينيراتور_كود_جينيراتور_تريال_فاليداتيون": "fastjsonschema.generator.CodeGenerator.trial_validation",
    "فاستجسونستشيما_جينيراتور_كود_جينيراتور_جينيرات_ريف": "fastjsonschema.generator.CodeGenerator.generate_ref",
    "فاستجسونستشيما_جينيراتور_كود_جينيراتور_جينيرات_فاليداتيون_فونكتيون": "fastjsonschema.generator.CodeGenerator.generate_validation_function",
    "فاستجسونستشيما_جينيراتور_كود_جينيراتور_جينيرات_فونك_كود": "fastjsonschema.generator.CodeGenerator.generate_func_code",
    "فاستجسونستشيما_جينيراتور_كود_جينيراتور_جينيرات_فونك_كود_بلوك": "fastjsonschema.generator.CodeGenerator.generate_func_code_block",
    "فاستجسونستشيما_جينيراتور_كود_جينيراتور_شغّل_جينيرات_فونكتيونس": "fastjsonschema.generator.CodeGenerator.run_generate_functions",
    "فاستجسونستشيما_جينيراتور_كود_جينيراتور_ل": "fastjsonschema.generator.CodeGenerator.l",
    "فاستجسونستشيما_جينيراتور_كود_جينيراتور_ي": "fastjsonschema.generator.CodeGenerator.e",
    "فاستجسونستشيما_جينيراتور_كود_جينيراتور_يكسك": "fastjsonschema.generator.CodeGenerator.exc",
    "فاستجسونستشيما_جينيراتور_ينفورك_قائمة": "fastjsonschema.generator.enforce_list",
    "فاستجسونستشيما_درافت_04_كود_جينيراتور_درافت_04": "fastjsonschema.draft04.CodeGeneratorDraft04",
    "فاستجسونستشيما_درافت_04_كود_جينيراتور_درافت_04_جينيرات_أدنى_بروبيرتيس": "fastjsonschema.draft04.CodeGeneratorDraft04.generate_min_properties",
    "فاستجسونستشيما_درافت_04_كود_جينيراتور_درافت_04_جينيرات_أدنى_طول": "fastjsonschema.draft04.CodeGeneratorDraft04.generate_min_length",
    "فاستجسونستشيما_درافت_04_كود_جينيراتور_درافت_04_جينيرات_أدنى_عناصر": "fastjsonschema.draft04.CodeGeneratorDraft04.generate_min_items",
    "فاستجسونستشيما_درافت_04_كود_جينيراتور_درافت_04_جينيرات_أقصى_بروبيرتيس": "fastjsonschema.draft04.CodeGeneratorDraft04.generate_max_properties",
    "فاستجسونستشيما_درافت_04_كود_جينيراتور_درافت_04_جينيرات_أقصى_طول": "fastjsonschema.draft04.CodeGeneratorDraft04.generate_max_length",
    "فاستجسونستشيما_درافت_04_كود_جينيراتور_درافت_04_جينيرات_أقصى_عناصر": "fastjsonschema.draft04.CodeGeneratorDraft04.generate_max_items",
    "فاستجسونستشيما_درافت_04_كود_جينيراتور_درافت_04_جينيرات_أي_من": "fastjsonschema.draft04.CodeGeneratorDraft04.generate_any_of",
    "فاستجسونستشيما_درافت_04_كود_جينيراتور_درافت_04_جينيرات_اديتيونال_بروبيرتيس": "fastjsonschema.draft04.CodeGeneratorDraft04.generate_additional_properties",
    "فاستجسونستشيما_درافت_04_كود_جينيراتور_درافت_04_جينيرات_باتيرن": "fastjsonschema.draft04.CodeGeneratorDraft04.generate_pattern",
    "فاستجسونستشيما_درافت_04_كود_جينيراتور_درافت_04_جينيرات_باتيرن_بروبيرتيس": "fastjsonschema.draft04.CodeGeneratorDraft04.generate_pattern_properties",
    "فاستجسونستشيما_درافت_04_كود_جينيراتور_درافت_04_جينيرات_بروبيرتيس": "fastjsonschema.draft04.CodeGeneratorDraft04.generate_properties",
    "فاستجسونستشيما_درافت_04_كود_جينيراتور_درافت_04_جينيرات_ديبيندينسيس": "fastjsonschema.draft04.CodeGeneratorDraft04.generate_dependencies",
    "فاستجسونستشيما_درافت_04_كود_جينيراتور_درافت_04_جينيرات_ريكويريد": "fastjsonschema.draft04.CodeGeneratorDraft04.generate_required",
    "فاستجسونستشيما_درافت_04_كود_جينيراتور_درافت_04_جينيرات_عناصر": "fastjsonschema.draft04.CodeGeneratorDraft04.generate_items",
    "فاستجسونستشيما_درافت_04_كود_جينيراتور_درافت_04_جينيرات_فريد_عناصر": "fastjsonschema.draft04.CodeGeneratorDraft04.generate_unique_items",
    "فاستجسونستشيما_درافت_04_كود_جينيراتور_درافت_04_جينيرات_فورمات": "fastjsonschema.draft04.CodeGeneratorDraft04.generate_format",
    "فاستجسونستشيما_درافت_04_كود_جينيراتور_درافت_04_جينيرات_كل_من": "fastjsonschema.draft04.CodeGeneratorDraft04.generate_all_of",
    "فاستجسونستشيما_درافت_04_كود_جينيراتور_درافت_04_جينيرات_ماكسيموم": "fastjsonschema.draft04.CodeGeneratorDraft04.generate_maximum",
    "فاستجسونستشيما_درافت_04_كود_جينيراتور_درافت_04_جينيرات_مولتيبل_من": "fastjsonschema.draft04.CodeGeneratorDraft04.generate_multiple_of",
    "فاستجسونستشيما_درافت_04_كود_جينيراتور_درافت_04_جينيرات_مينيموم": "fastjsonschema.draft04.CodeGeneratorDraft04.generate_minimum",
    "فاستجسونستشيما_درافت_04_كود_جينيراتور_درافت_04_جينيرات_نوت": "fastjsonschema.draft04.CodeGeneratorDraft04.generate_not",
    "فاستجسونستشيما_درافت_04_كود_جينيراتور_درافت_04_جينيرات_نوع": "fastjsonschema.draft04.CodeGeneratorDraft04.generate_type",
    "فاستجسونستشيما_درافت_04_كود_جينيراتور_درافت_04_جينيرات_واحد_من": "fastjsonschema.draft04.CodeGeneratorDraft04.generate_one_of",
    "فاستجسونستشيما_درافت_04_كود_جينيراتور_درافت_04_جينيرات_ينوم": "fastjsonschema.draft04.CodeGeneratorDraft04.generate_enum",
    "فاستجسونستشيما_درافت_06_كود_جينيراتور_درافت_06": "fastjsonschema.draft06.CodeGeneratorDraft06",
    "فاستجسونستشيما_درافت_06_كود_جينيراتور_درافت_06_جينيرات_بروبيرتي_ناميس": "fastjsonschema.draft06.CodeGeneratorDraft06.generate_property_names",
    "فاستجسونستشيما_درافت_06_كود_جينيراتور_درافت_06_جينيرات_بولين_ستشيما": "fastjsonschema.draft06.CodeGeneratorDraft06.generate_boolean_schema",
    "فاستجسونستشيما_درافت_06_كود_جينيراتور_درافت_06_جينيرات_كونست": "fastjsonschema.draft06.CodeGeneratorDraft06.generate_const",
    "فاستجسونستشيما_درافت_06_كود_جينيراتور_درافت_06_جينيرات_ماكسيموم": "fastjsonschema.draft06.CodeGeneratorDraft06.generate_maximum",
    "فاستجسونستشيما_درافت_06_كود_جينيراتور_درافت_06_جينيرات_مينيموم": "fastjsonschema.draft06.CodeGeneratorDraft06.generate_minimum",
    "فاستجسونستشيما_درافت_06_كود_جينيراتور_درافت_06_جينيرات_نوع": "fastjsonschema.draft06.CodeGeneratorDraft06.generate_type",
    "فاستجسونستشيما_درافت_06_كود_جينيراتور_درافت_06_جينيرات_يحتوي": "fastjsonschema.draft06.CodeGeneratorDraft06.generate_contains",
    "فاستجسونستشيما_درافت_06_كود_جينيراتور_درافت_06_جينيرات_يكسكلوسيف_ماكسيموم": "fastjsonschema.draft06.CodeGeneratorDraft06.generate_exclusive_maximum",
    "فاستجسونستشيما_درافت_06_كود_جينيراتور_درافت_06_جينيرات_يكسكلوسيف_مينيموم": "fastjsonschema.draft06.CodeGeneratorDraft06.generate_exclusive_minimum",
    "فاستجسونستشيما_درافت_07_كود_جينيراتور_درافت_07": "fastjsonschema.draft07.CodeGeneratorDraft07",
    "فاستجسونستشيما_درافت_07_كود_جينيراتور_درافت_07_جينيرات_كونتينت_ميديا_نوع": "fastjsonschema.draft07.CodeGeneratorDraft07.generate_content_media_type",
    "فاستجسونستشيما_درافت_07_كود_جينيراتور_درافت_07_جينيرات_كونتينت_ينكودينج": "fastjsonschema.draft07.CodeGeneratorDraft07.generate_content_encoding",
    "فاستجسونستشيما_درافت_07_كود_جينيراتور_درافت_07_جينيرات_يف_ثين_يلس": "fastjsonschema.draft07.CodeGeneratorDraft07.generate_if_then_else",
    "فاستجسونستشيما_درافت_2019_كود_جينيراتور_درافت_2019": "fastjsonschema.draft2019.CodeGeneratorDraft2019",
    "فاستجسونستشيما_ريف_ريسولفير_جلب_يد": "fastjsonschema.ref_resolver.get_id",
    "فاستجسونستشيما_ريف_ريسولفير_ريسولف_ريموت": "fastjsonschema.ref_resolver.resolve_remote",
    "فاستجسونستشيما_ريف_ريسولفير_ريسولف_مسار": "fastjsonschema.ref_resolver.resolve_path",
    "فاستجسونستشيما_ريف_ريسولفير_ريف_ريسولفير": "fastjsonschema.ref_resolver.RefResolver",
    "فاستجسونستشيما_ريف_ريسولفير_ريف_ريسولفير_جلب_سكوب_اسم": "fastjsonschema.ref_resolver.RefResolver.get_scope_name",
    "فاستجسونستشيما_ريف_ريسولفير_ريف_ريسولفير_جلب_وري": "fastjsonschema.ref_resolver.RefResolver.get_uri",
    "فاستجسونستشيما_ريف_ريسولفير_ريف_ريسولفير_ريسولفينج": "fastjsonschema.ref_resolver.RefResolver.resolving",
    "فاستجسونستشيما_ريف_ريسولفير_ريف_ريسولفير_فروم_ستشيما": "fastjsonschema.ref_resolver.RefResolver.from_schema",
    "فاستجسونستشيما_ريف_ريسولفير_ريف_ريسولفير_والك": "fastjsonschema.ref_resolver.RefResolver.walk",
    "فاستجسونستشيما_ريف_ريسولفير_ريف_ريسولفير_ين_سكوب": "fastjsonschema.ref_resolver.RefResolver.in_scope",
    "فاستجسونستشيما_ريف_ريسولفير_نورماليز": "fastjsonschema.ref_resolver.normalize",
    "فاستجسونستشيما_فاليدات": "fastjsonschema.validate",
    "فاستجسونستشيما_كومبيل": "fastjsonschema.compile",
    "فاستجسونستشيما_كومبيل_إلى_كود": "fastjsonschema.compile_to_code",
    "فاستجسونستشيما_يكسيبتيونس_جسون_ستشيما_استثناء": "fastjsonschema.exceptions.JsonSchemaException",
    "فاستجسونستشيما_يكسيبتيونس_جسون_ستشيما_ديفينيتيون_استثناء": "fastjsonschema.exceptions.JsonSchemaDefinitionException",
    "فاستجسونستشيما_يكسيبتيونس_جسون_ستشيما_قيم_استثناء": "fastjsonschema.exceptions.JsonSchemaValuesException",
    "فاستجسونستشيما_يكسيبتيونس_جسون_ستشيما_قيمة_استثناء": "fastjsonschema.exceptions.JsonSchemaValueException",
    "فاستجسونستشيما_يندينت_يندينت": "fastjsonschema.indent.Indent",
    "فاستجسونستشيما_يندينت_يندينت_2": "fastjsonschema.indent.indent",
}

FASTJSONSCHEMA_CONSTS = {
    "فاستجسونستشيما_جينيراتور_فاليداتيون_يكسيبتيونس": "fastjsonschema.generator.VALIDATION_EXCEPTIONS",
    "فاستجسونستشيما_جينيراتور_كود_جينيراتور_يندينت": "fastjsonschema.generator.CodeGenerator.INDENT",
    "فاستجسونستشيما_درافت_04_DATE_REGEX": "fastjsonschema.draft04.DATE_REGEX",
    "فاستجسونستشيما_درافت_04_فاليداتيون_يكسيبتيونس": "fastjsonschema.draft04.VALIDATION_EXCEPTIONS",
    "فاستجسونستشيما_درافت_06_فاليداتيون_يكسيبتيونس": "fastjsonschema.draft06.VALIDATION_EXCEPTIONS",
    "فاستجسونستشيما_درافت_07_DATE_REGEX": "fastjsonschema.draft07.DATE_REGEX",
    "فاستجسونستشيما_درافت_07_فاليداتيون_يكسيبتيونس": "fastjsonschema.draft07.VALIDATION_EXCEPTIONS",
    "فاستجسونستشيما_ريف_ريسولفير_MAX_ستشيما_WALK_DEPTH": "fastjsonschema.ref_resolver.MAX_SCHEMA_WALK_DEPTH",
    "فاستجسونستشيما_فيرسيون": "fastjsonschema.VERSION",
    "فاستجسونستشيما_فيرسيون_فيرسيون": "fastjsonschema.version.VERSION",
}

IMPORT_MODULES = ['fastjsonschema', 'fastjsonschema.draft04', 'fastjsonschema.draft06', 'fastjsonschema.draft07', 'fastjsonschema.draft2019', 'fastjsonschema.exceptions', 'fastjsonschema.generator', 'fastjsonschema.indent', 'fastjsonschema.ref_resolver', 'fastjsonschema.version']
IMPORT_CHECK = r"(?<![\w.])(?:fastjsonschema)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTJSONSCHEMA_HELP = [
    "# fastjsonschema - مكتبة fastjsonschema للغة APL",
]

_FASTJSONSCHEMA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastjsonschema_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTJSONSCHEMA_CONSTS:
        return FASTJSONSCHEMA_CONSTS[word]
    if word in FASTJSONSCHEMA_FUNCS:
        return FASTJSONSCHEMA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTJSONSCHEMA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTJSONSCHEMA_TOKEN.sub(_fastjsonschema_replace, text)
