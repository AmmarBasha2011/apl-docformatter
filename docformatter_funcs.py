"""مولّد تلقائياً — مكتبة docformatter لـ APL.

تنسيق نصوص التوثيق.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية docformatter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DOCFORMATTER_FUNCS = {
    "دوك_فورماتر_باتيرنس_ريست_دو_جد_ريست_ديريكتيفيس": "docformatter.patterns.rest.do_find_rest_directives",
    "دوك_فورماتر_باتيرنس_ريست_دو_جد_ينلين_ريست_ماركوب": "docformatter.patterns.rest.do_find_inline_rest_markup",
    "دوك_فورماتر_باتيرنس_فيلدس_دو_جد_فيلد_ليستس": "docformatter.patterns.fields.do_find_field_lists",
    "دوك_فورماتر_باتيرنس_فيلدس_يس_جوجل_فيلد_قائمة": "docformatter.patterns.fields.is_google_field_list",
    "دوك_فورماتر_باتيرنس_فيلدس_يس_سفينكس_فيلد_قائمة": "docformatter.patterns.fields.is_sphinx_field_list",
    "دوك_فورماتر_باتيرنس_فيلدس_يس_فيلد_قائمة": "docformatter.patterns.fields.is_field_list",
    "دوك_فورماتر_باتيرنس_فيلدس_يس_نومبي_فيلد_قائمة": "docformatter.patterns.fields.is_numpy_field_list",
    "دوك_فورماتر_باتيرنس_فيلدس_يس_وسير_ديفينيد_فيلد_قائمة": "docformatter.patterns.fields.is_user_defined_field_list",
    "دوك_فورماتر_باتيرنس_فيلدس_يس_يبيتيكست_فيلد_قائمة": "docformatter.patterns.fields.is_epytext_field_list",
    "دوك_فورماتر_باتيرنس_ليستس_يس_بوليت_قائمة": "docformatter.patterns.lists.is_bullet_list",
    "دوك_فورماتر_باتيرنس_ليستس_يس_خيار_قائمة": "docformatter.patterns.lists.is_option_list",
    "دوك_فورماتر_باتيرنس_ليستس_يس_ديفينيتيون_قائمة": "docformatter.patterns.lists.is_definition_list",
    "دوك_فورماتر_باتيرنس_ليستس_يس_نوع_من_قائمة": "docformatter.patterns.lists.is_type_of_list",
    "دوك_فورماتر_باتيرنس_ليستس_يس_هيوريستيك_قائمة": "docformatter.patterns.lists.is_heuristic_list",
    "دوك_فورماتر_باتيرنس_ليستس_يس_ينوميراتيد_قائمة": "docformatter.patterns.lists.is_enumerated_list",
    "دوك_فورماتر_باتيرنس_ميسك_يس_بروبابلي_بيجينينج_من_سينتينك": "docformatter.patterns.misc.is_probably_beginning_of_sentence",
    "دوك_فورماتر_باتيرنس_ميسك_يس_سوم_رتّب_من_كود": "docformatter.patterns.misc.is_some_sort_of_code",
    "دوك_فورماتر_باتيرنس_ميسك_يس_ليتيرال_بلوك": "docformatter.patterns.misc.is_literal_block",
    "دوك_فورماتر_باتيرنس_ميسك_يس_نص_كونستانت": "docformatter.patterns.misc.is_string_constant",
    "دوك_فورماتر_باتيرنس_ميسك_يس_ينلين_ماث": "docformatter.patterns.misc.is_inline_math",
    "دوك_فورماتر_باتيرنس_هيديرس_يس_اليمبيك_هيدير": "docformatter.patterns.headers.is_alembic_header",
    "دوك_فورماتر_باتيرنس_هيديرس_يس_ريست_سيكتيون_هيدير": "docformatter.patterns.headers.is_rest_section_header",
    "دوك_فورماتر_باتيرنس_هيديرس_يس_نومبي_سيكتيون_هيدير": "docformatter.patterns.headers.is_numpy_section_header",
    "دوك_فورماتر_باتيرنس_ورل_دو_جد_لينكس": "docformatter.patterns.url.do_find_links",
    "دوك_فورماتر_باتيرنس_ورل_دو_سكيب_لينك": "docformatter.patterns.url.do_skip_link",
    "دوك_فورماتر_سترينجس_دو_جد_الأقصر_يندينتاتيون": "docformatter.strings.do_find_shortest_indentation",
    "دوك_فورماتر_سترينجس_دو_ريندينت": "docformatter.strings.do_reindent",
    "دوك_فورماتر_سترينجس_دو_ستريب_دوكسترينج": "docformatter.strings.do_strip_docstring",
    "دوك_فورماتر_سترينجس_دو_ستريب_ليدينج_بلانك_أسطر": "docformatter.strings.do_strip_leading_blank_lines",
    "دوك_فورماتر_سترينجس_دو_قسّم_أول_سينتينك": "docformatter.strings.do_split_first_sentence",
    "دوك_فورماتر_سترينجس_دو_قسّم_ديسكريبتيون": "docformatter.strings.do_split_description",
    "دوك_فورماتر_سترينجس_دو_قسّم_سوماري": "docformatter.strings.do_split_summary",
    "دوك_فورماتر_سترينجس_دو_قسّم_سوماري_اند_ديسكريبتيون": "docformatter.strings.do_split_summary_and_description",
    "دوك_فورماتر_سترينجس_دو_كلين_يكسيس_وهيتيسباك": "docformatter.strings.do_clean_excess_whitespace",
    "دوك_فورماتر_سترينجس_دو_نورماليز_سطر": "docformatter.strings.do_normalize_line",
    "دوك_فورماتر_سترينجس_دو_نورماليز_سطر_يندينجس": "docformatter.strings.do_normalize_line_endings",
    "دوك_فورماتر_سترينجس_دو_نورماليز_سوماري": "docformatter.strings.do_normalize_summary",
    "دوك_فورماتر_سترينجس_ديسكريبتيون_إلى_قائمة": "docformatter.strings.description_to_list",
    "دوك_فورماتر_فورمات_فورمات_نتيجة": "docformatter.format.FormatResult",
    "دوك_فورماتر_فورمات_فورماتير": "docformatter.format.Formatter",
    "دوك_فورماتر_فورمات_فورماتير_دو_فورمات_ستاندارد_ين": "docformatter.format.Formatter.do_format_standard_in",
    "دوك_فورماتر_فورمات_فورماتير_دو_فورمات_فيليس": "docformatter.format.Formatter.do_format_files",
    "دوك_فورماتر_كلاسيفي_دو_جد_دوكسترينج_بلوكس": "docformatter.classify.do_find_docstring_blocks",
    "دوك_فورماتر_كلاسيفي_يس_اتريبوت_دوكسترينج": "docformatter.classify.is_attribute_docstring",
    "دوك_فورماتر_كلاسيفي_يس_دوكسترينج_عند_نهاية_من_ملف": "docformatter.classify.is_docstring_at_end_of_file",
    "دوك_فورماتر_كلاسيفي_يس_ديفينيتيون_سطر": "docformatter.classify.is_definition_line",
    "دوك_فورماتر_كلاسيفي_يس_سطر_فولوينج_يندينت": "docformatter.classify.is_line_following_indent",
    "دوك_فورماتر_كلاسيفي_يس_ف_نص": "docformatter.classify.is_f_string",
    "دوك_فورماتر_كلاسيفي_يس_فونكتيون_ور_ميثود_دوكسترينج": "docformatter.classify.is_function_or_method_docstring",
    "دوك_فورماتر_كلاسيفي_يس_كلاس_دوكسترينج": "docformatter.classify.is_class_docstring",
    "دوك_فورماتر_كلاسيفي_يس_كلوسينج_كوتيس": "docformatter.classify.is_closing_quotes",
    "دوك_فورماتر_كلاسيفي_يس_كود_سطر": "docformatter.classify.is_code_line",
    "دوك_فورماتر_كلاسيفي_يس_مودول_دوكسترينج": "docformatter.classify.is_module_docstring",
    "دوك_فورماتر_كلاسيفي_يس_نص_فاريابل": "docformatter.classify.is_string_variable",
    "دوك_فورماتر_كلاسيفي_يس_نيستيد_ديفينيتيون_سطر": "docformatter.classify.is_nested_definition_line",
    "دوك_فورماتر_كلاسيفي_يس_نيولين_كونتينواتيون": "docformatter.classify.is_newline_continuation",
    "دوك_فورماتر_كلاسيفي_يس_ينلين_كومينت": "docformatter.classify.is_inline_comment",
    "دوك_فورماتر_كونفيجوراتيون_كونفيجوراتير": "docformatter.configuration.Configurater",
    "دوك_فورماتر_كونفيجوراتيون_كونفيجوراتير_دو_بارس_ارجومينتس": "docformatter.configuration.Configurater.do_parse_arguments",
    "دوك_فورماتر_وتيل_بريفير_فيلد_وفير_ورل": "docformatter.util.prefer_field_over_url",
    "دوك_فورماتر_وتيل_جد_بي_فيليس": "docformatter.util.find_py_files",
    "دوك_فورماتر_وتيل_يس_ين_مدى": "docformatter.util.is_in_range",
    "دوك_فورماتر_وتيل_يملك_كوريكت_طول": "docformatter.util.has_correct_length",
    "دوك_فورماتر_ورابيرس_ديسكريبتيون_دو_أغلق_ديسكريبتيون": "docformatter.wrappers.description.do_close_description",
    "دوك_فورماتر_ورابيرس_ديسكريبتيون_دو_وراب_ديسكريبتيون": "docformatter.wrappers.description.do_wrap_description",
    "دوك_فورماتر_ورابيرس_سوماري_دو_وراب_سوماري": "docformatter.wrappers.summary.do_wrap_summary",
    "دوك_فورماتر_ورابيرس_سوماري_دو_ونوراب_سوماري": "docformatter.wrappers.summary.do_unwrap_summary",
    "دوك_فورماتر_ورابيرس_فيلدس_دو_وراب_فيلد_ليستس": "docformatter.wrappers.fields.do_wrap_field_lists",
    "دوك_فورماتر_ورابيرس_ورل_دو_وراب_ورلس": "docformatter.wrappers.url.do_wrap_urls",
    "دوك_فورماتر_ينكود_ينكودير": "docformatter.encode.Encoder",
    "دوك_فورماتر_ينكود_ينكودير_دو_افتح_ويث_ينكودينج": "docformatter.encode.Encoder.do_open_with_encoding",
    "دوك_فورماتر_ينكود_ينكودير_دو_جد_نيولين": "docformatter.encode.Encoder.do_find_newline",
    "دوك_فورماتر_ينكود_ينكودير_دو_ديتيكت_ينكودينج": "docformatter.encode.Encoder.do_detect_encoding",
}

DOCFORMATTER_CONSTS = {
    "دوك_فورماتر_ENUM_REGEX": "docformatter.ENUM_REGEX",
    "دوك_فورماتر_NUMPY_REGEX": "docformatter.NUMPY_REGEX",
    "دوك_فورماتر_NUMPY_سيكتيون_REGEX": "docformatter.NUMPY_SECTION_REGEX",
    "دوك_فورماتر_PY312": "docformatter.PY312",
    "دوك_فورماتر_REST_ديريكتيف_REGEX": "docformatter.REST_DIRECTIVE_REGEX",
    "دوك_فورماتر_REST_سيكتيون_REGEX": "docformatter.REST_SECTION_REGEX",
    "دوك_فورماتر_REST_ينلين_REGEX": "docformatter.REST_INLINE_REGEX",
    "دوك_فورماتر_URL_REGEX": "docformatter.URL_REGEX",
    "دوك_فورماتر_URL_SKIP_REGEX": "docformatter.URL_SKIP_REGEX",
    "دوك_فورماتر_افتراضي_يندينت": "docformatter.DEFAULT_INDENT",
    "دوك_فورماتر_اليمبيك_REGEX": "docformatter.ALEMBIC_REGEX",
    "دوك_فورماتر_باتيرنس_ENUM_REGEX": "docformatter.patterns.ENUM_REGEX",
    "دوك_فورماتر_باتيرنس_NUMPY_REGEX": "docformatter.patterns.NUMPY_REGEX",
    "دوك_فورماتر_باتيرنس_NUMPY_سيكتيون_REGEX": "docformatter.patterns.NUMPY_SECTION_REGEX",
    "دوك_فورماتر_باتيرنس_REST_ديريكتيف_REGEX": "docformatter.patterns.REST_DIRECTIVE_REGEX",
    "دوك_فورماتر_باتيرنس_REST_سيكتيون_REGEX": "docformatter.patterns.REST_SECTION_REGEX",
    "دوك_فورماتر_باتيرنس_REST_ينلين_REGEX": "docformatter.patterns.REST_INLINE_REGEX",
    "دوك_فورماتر_باتيرنس_URL_REGEX": "docformatter.patterns.URL_REGEX",
    "دوك_فورماتر_باتيرنس_URL_SKIP_REGEX": "docformatter.patterns.URL_SKIP_REGEX",
    "دوك_فورماتر_باتيرنس_اليمبيك_REGEX": "docformatter.patterns.ALEMBIC_REGEX",
    "دوك_فورماتر_باتيرنس_بوليت_REGEX": "docformatter.patterns.BULLET_REGEX",
    "دوك_فورماتر_باتيرنس_جوجل_REGEX": "docformatter.patterns.GOOGLE_REGEX",
    "دوك_فورماتر_باتيرنس_خيار_REGEX": "docformatter.patterns.OPTION_REGEX",
    "دوك_فورماتر_باتيرنس_ريست_REST_ديريكتيف_REGEX": "docformatter.patterns.rest.REST_DIRECTIVE_REGEX",
    "دوك_فورماتر_باتيرنس_ريست_REST_ينلين_REGEX": "docformatter.patterns.rest.REST_INLINE_REGEX",
    "دوك_فورماتر_باتيرنس_سفينكس_REGEX": "docformatter.patterns.SPHINX_REGEX",
    "دوك_فورماتر_باتيرنس_فيلدس_NUMPY_REGEX": "docformatter.patterns.fields.NUMPY_REGEX",
    "دوك_فورماتر_باتيرنس_فيلدس_جوجل_REGEX": "docformatter.patterns.fields.GOOGLE_REGEX",
    "دوك_فورماتر_باتيرنس_فيلدس_سفينكس_REGEX": "docformatter.patterns.fields.SPHINX_REGEX",
    "دوك_فورماتر_باتيرنس_فيلدس_يبيتيكست_REGEX": "docformatter.patterns.fields.EPYTEXT_REGEX",
    "دوك_فورماتر_باتيرنس_ليتيرال_REGEX": "docformatter.patterns.LITERAL_REGEX",
    "دوك_فورماتر_باتيرنس_ليستس_ENUM_REGEX": "docformatter.patterns.lists.ENUM_REGEX",
    "دوك_فورماتر_باتيرنس_ليستس_بوليت_REGEX": "docformatter.patterns.lists.BULLET_REGEX",
    "دوك_فورماتر_باتيرنس_ليستس_خيار_REGEX": "docformatter.patterns.lists.OPTION_REGEX",
    "دوك_فورماتر_باتيرنس_ليستس_هيوريستيك_MIN_LIST_اسبيكت_RATIO": "docformatter.patterns.lists.HEURISTIC_MIN_LIST_ASPECT_RATIO",
    "دوك_فورماتر_باتيرنس_ميسك_URL_REGEX": "docformatter.patterns.misc.URL_REGEX",
    "دوك_فورماتر_باتيرنس_ميسك_ليتيرال_REGEX": "docformatter.patterns.misc.LITERAL_REGEX",
    "دوك_فورماتر_باتيرنس_هيديرس_NUMPY_سيكتيون_REGEX": "docformatter.patterns.headers.NUMPY_SECTION_REGEX",
    "دوك_فورماتر_باتيرنس_هيديرس_REST_سيكتيون_REGEX": "docformatter.patterns.headers.REST_SECTION_REGEX",
    "دوك_فورماتر_باتيرنس_هيديرس_اليمبيك_REGEX": "docformatter.patterns.headers.ALEMBIC_REGEX",
    "دوك_فورماتر_باتيرنس_هيوريستيك_MIN_LIST_اسبيكت_RATIO": "docformatter.patterns.HEURISTIC_MIN_LIST_ASPECT_RATIO",
    "دوك_فورماتر_باتيرنس_ورل_URL_REGEX": "docformatter.patterns.url.URL_REGEX",
    "دوك_فورماتر_باتيرنس_ورل_URL_SKIP_REGEX": "docformatter.patterns.url.URL_SKIP_REGEX",
    "دوك_فورماتر_باتيرنس_يبيتيكست_REGEX": "docformatter.patterns.EPYTEXT_REGEX",
    "دوك_فورماتر_بوليت_REGEX": "docformatter.BULLET_REGEX",
    "دوك_فورماتر_جوجل_REGEX": "docformatter.GOOGLE_REGEX",
    "دوك_فورماتر_خيار_REGEX": "docformatter.OPTION_REGEX",
    "دوك_فورماتر_سفينكس_REGEX": "docformatter.SPHINX_REGEX",
    "دوك_فورماتر_كلاسيفي_PY312": "docformatter.classify.PY312",
    "دوك_فورماتر_كونستانتس_CODE_باتيرن_REGEX": "docformatter.constants.CODE_PATTERN_REGEX",
    "دوك_فورماتر_كونستانتس_ENUM_REGEX": "docformatter.constants.ENUM_REGEX",
    "دوك_فورماتر_كونستانتس_NUMPY_REGEX": "docformatter.constants.NUMPY_REGEX",
    "دوك_فورماتر_كونستانتس_NUMPY_سيكتيون_REGEX": "docformatter.constants.NUMPY_SECTION_REGEX",
    "دوك_فورماتر_كونستانتس_REST_ديريكتيف_REGEX": "docformatter.constants.REST_DIRECTIVE_REGEX",
    "دوك_فورماتر_كونستانتس_REST_سيكتيون_REGEX": "docformatter.constants.REST_SECTION_REGEX",
    "دوك_فورماتر_كونستانتس_REST_ينلين_REGEX": "docformatter.constants.REST_INLINE_REGEX",
    "دوك_فورماتر_كونستانتس_URL_REGEX": "docformatter.constants.URL_REGEX",
    "دوك_فورماتر_كونستانتس_URL_SKIP_REGEX": "docformatter.constants.URL_SKIP_REGEX",
    "دوك_فورماتر_كونستانتس_URL_باتيرنس": "docformatter.constants.URL_PATTERNS",
    "دوك_فورماتر_كونستانتس_افتراضي_يندينت": "docformatter.constants.DEFAULT_INDENT",
    "دوك_فورماتر_كونستانتس_اليمبيك_REGEX": "docformatter.constants.ALEMBIC_REGEX",
    "دوك_فورماتر_كونستانتس_بوليت_REGEX": "docformatter.constants.BULLET_REGEX",
    "دوك_فورماتر_كونستانتس_جوجل_REGEX": "docformatter.constants.GOOGLE_REGEX",
    "دوك_فورماتر_كونستانتس_خيار_REGEX": "docformatter.constants.OPTION_REGEX",
    "دوك_فورماتر_كونستانتس_سفينكس_FIELD_باتيرنس": "docformatter.constants.SPHINX_FIELD_PATTERNS",
    "دوك_فورماتر_كونستانتس_سفينكس_REGEX": "docformatter.constants.SPHINX_REGEX",
    "دوك_فورماتر_كونستانتس_ليتيرال_REGEX": "docformatter.constants.LITERAL_REGEX",
    "دوك_فورماتر_كونستانتس_هيوريستيك_MIN_LIST_اسبيكت_RATIO": "docformatter.constants.HEURISTIC_MIN_LIST_ASPECT_RATIO",
    "دوك_فورماتر_كونستانتس_يبيتيكست_REGEX": "docformatter.constants.EPYTEXT_REGEX",
    "دوك_فورماتر_ليتيرال_REGEX": "docformatter.LITERAL_REGEX",
    "دوك_فورماتر_هيوريستيك_MIN_LIST_اسبيكت_RATIO": "docformatter.HEURISTIC_MIN_LIST_ASPECT_RATIO",
    "دوك_فورماتر_ورابيرس_افتراضي_يندينت": "docformatter.wrappers.DEFAULT_INDENT",
    "دوك_فورماتر_ورابيرس_فيلدس_افتراضي_يندينت": "docformatter.wrappers.fields.DEFAULT_INDENT",
    "دوك_فورماتر_يبيتيكست_REGEX": "docformatter.EPYTEXT_REGEX",
    "دوك_فورماتر_ينكود_ينكودير_CR": "docformatter.encode.Encoder.CR",
    "دوك_فورماتر_ينكود_ينكودير_CRLF": "docformatter.encode.Encoder.CRLF",
    "دوك_فورماتر_ينكود_ينكودير_LF": "docformatter.encode.Encoder.LF",
    "دوك_فورماتر_ينكود_ينكودير_افتراضي_ينكودينج": "docformatter.encode.Encoder.DEFAULT_ENCODING",
}

IMPORT_MODULES = ['docformatter', 'docformatter.classify', 'docformatter.configuration', 'docformatter.constants', 'docformatter.encode', 'docformatter.format', 'docformatter.patterns', 'docformatter.patterns.fields', 'docformatter.patterns.headers', 'docformatter.patterns.lists', 'docformatter.patterns.misc', 'docformatter.patterns.rest', 'docformatter.patterns.url', 'docformatter.strings', 'docformatter.util', 'docformatter.wrappers', 'docformatter.wrappers.description', 'docformatter.wrappers.fields', 'docformatter.wrappers.summary', 'docformatter.wrappers.url']
IMPORT_CHECK = r"(?<![\w.])(?:docformatter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DOCFORMATTER_HELP = [
    "# docformatter - تنسيق نصوص التوثيق",
]

_DOCFORMATTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _docformatter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DOCFORMATTER_CONSTS:
        return DOCFORMATTER_CONSTS[word]
    if word in DOCFORMATTER_FUNCS:
        return DOCFORMATTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DOCFORMATTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DOCFORMATTER_TOKEN.sub(_docformatter_replace, text)
