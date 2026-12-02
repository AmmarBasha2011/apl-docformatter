# مكتبة docformatter للغة APL

تنسيق نصوص التوثيق. كلمات عربية للغة APL تلف حزمة Python الحقيقية `docformatter`.

## التثبيت

```
عمار مكتبة تحميل docformatter
```

أو من داخل مشروعك:

```apl
استورد docformatter
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `docformatter`، فلازم تكون متسطبة:

```
pip install docformatter
```

## الكلمات اللي بتضيفها

**151 عنصراً عربياً** (الدوال: 73، الثوابت: 78).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دوك_فورماتر_باتيرنس_ريست_دو_جد_ريست_ديريكتيفيس` | `docformatter.patterns.rest.do_find_rest_directives` | دالة |
| `دوك_فورماتر_باتيرنس_ريست_دو_جد_ينلين_ريست_ماركوب` | `docformatter.patterns.rest.do_find_inline_rest_markup` | دالة |
| `دوك_فورماتر_باتيرنس_فيلدس_دو_جد_فيلد_ليستس` | `docformatter.patterns.fields.do_find_field_lists` | دالة |
| `دوك_فورماتر_باتيرنس_فيلدس_يس_جوجل_فيلد_قائمة` | `docformatter.patterns.fields.is_google_field_list` | دالة |
| `دوك_فورماتر_باتيرنس_فيلدس_يس_سفينكس_فيلد_قائمة` | `docformatter.patterns.fields.is_sphinx_field_list` | دالة |
| `دوك_فورماتر_باتيرنس_فيلدس_يس_فيلد_قائمة` | `docformatter.patterns.fields.is_field_list` | دالة |
| `دوك_فورماتر_باتيرنس_فيلدس_يس_نومبي_فيلد_قائمة` | `docformatter.patterns.fields.is_numpy_field_list` | دالة |
| `دوك_فورماتر_باتيرنس_فيلدس_يس_وسير_ديفينيد_فيلد_قائمة` | `docformatter.patterns.fields.is_user_defined_field_list` | دالة |
| `دوك_فورماتر_باتيرنس_فيلدس_يس_يبيتيكست_فيلد_قائمة` | `docformatter.patterns.fields.is_epytext_field_list` | دالة |
| `دوك_فورماتر_باتيرنس_ليستس_يس_بوليت_قائمة` | `docformatter.patterns.lists.is_bullet_list` | دالة |
| `دوك_فورماتر_باتيرنس_ليستس_يس_خيار_قائمة` | `docformatter.patterns.lists.is_option_list` | دالة |
| `دوك_فورماتر_باتيرنس_ليستس_يس_ديفينيتيون_قائمة` | `docformatter.patterns.lists.is_definition_list` | دالة |
| `دوك_فورماتر_باتيرنس_ليستس_يس_نوع_من_قائمة` | `docformatter.patterns.lists.is_type_of_list` | دالة |
| `دوك_فورماتر_باتيرنس_ليستس_يس_هيوريستيك_قائمة` | `docformatter.patterns.lists.is_heuristic_list` | دالة |
| `دوك_فورماتر_باتيرنس_ليستس_يس_ينوميراتيد_قائمة` | `docformatter.patterns.lists.is_enumerated_list` | دالة |
| `دوك_فورماتر_باتيرنس_ميسك_يس_بروبابلي_بيجينينج_من_سينتينك` | `docformatter.patterns.misc.is_probably_beginning_of_sentence` | دالة |
| `دوك_فورماتر_باتيرنس_ميسك_يس_سوم_رتّب_من_كود` | `docformatter.patterns.misc.is_some_sort_of_code` | دالة |
| `دوك_فورماتر_باتيرنس_ميسك_يس_ليتيرال_بلوك` | `docformatter.patterns.misc.is_literal_block` | دالة |
| `دوك_فورماتر_باتيرنس_ميسك_يس_نص_كونستانت` | `docformatter.patterns.misc.is_string_constant` | دالة |
| `دوك_فورماتر_باتيرنس_ميسك_يس_ينلين_ماث` | `docformatter.patterns.misc.is_inline_math` | دالة |
| `دوك_فورماتر_باتيرنس_هيديرس_يس_اليمبيك_هيدير` | `docformatter.patterns.headers.is_alembic_header` | دالة |
| `دوك_فورماتر_باتيرنس_هيديرس_يس_ريست_سيكتيون_هيدير` | `docformatter.patterns.headers.is_rest_section_header` | دالة |
| `دوك_فورماتر_باتيرنس_هيديرس_يس_نومبي_سيكتيون_هيدير` | `docformatter.patterns.headers.is_numpy_section_header` | دالة |
| `دوك_فورماتر_باتيرنس_ورل_دو_جد_لينكس` | `docformatter.patterns.url.do_find_links` | دالة |
| `دوك_فورماتر_باتيرنس_ورل_دو_سكيب_لينك` | `docformatter.patterns.url.do_skip_link` | دالة |
| `دوك_فورماتر_سترينجس_دو_جد_الأقصر_يندينتاتيون` | `docformatter.strings.do_find_shortest_indentation` | دالة |
| `دوك_فورماتر_سترينجس_دو_ريندينت` | `docformatter.strings.do_reindent` | دالة |
| `دوك_فورماتر_سترينجس_دو_ستريب_دوكسترينج` | `docformatter.strings.do_strip_docstring` | دالة |
| `دوك_فورماتر_سترينجس_دو_ستريب_ليدينج_بلانك_أسطر` | `docformatter.strings.do_strip_leading_blank_lines` | دالة |
| `دوك_فورماتر_سترينجس_دو_قسّم_أول_سينتينك` | `docformatter.strings.do_split_first_sentence` | دالة |
| `دوك_فورماتر_سترينجس_دو_قسّم_ديسكريبتيون` | `docformatter.strings.do_split_description` | دالة |
| `دوك_فورماتر_سترينجس_دو_قسّم_سوماري` | `docformatter.strings.do_split_summary` | دالة |
| `دوك_فورماتر_سترينجس_دو_قسّم_سوماري_اند_ديسكريبتيون` | `docformatter.strings.do_split_summary_and_description` | دالة |
| `دوك_فورماتر_سترينجس_دو_كلين_يكسيس_وهيتيسباك` | `docformatter.strings.do_clean_excess_whitespace` | دالة |
| `دوك_فورماتر_سترينجس_دو_نورماليز_سطر` | `docformatter.strings.do_normalize_line` | دالة |
| `دوك_فورماتر_سترينجس_دو_نورماليز_سطر_يندينجس` | `docformatter.strings.do_normalize_line_endings` | دالة |
| `دوك_فورماتر_سترينجس_دو_نورماليز_سوماري` | `docformatter.strings.do_normalize_summary` | دالة |
| `دوك_فورماتر_سترينجس_ديسكريبتيون_إلى_قائمة` | `docformatter.strings.description_to_list` | دالة |
| `دوك_فورماتر_فورمات_فورمات_نتيجة` | `docformatter.format.FormatResult` | دالة |
| `دوك_فورماتر_فورمات_فورماتير` | `docformatter.format.Formatter` | دالة |
| `دوك_فورماتر_فورمات_فورماتير_دو_فورمات_ستاندارد_ين` | `docformatter.format.Formatter.do_format_standard_in` | دالة |
| `دوك_فورماتر_فورمات_فورماتير_دو_فورمات_فيليس` | `docformatter.format.Formatter.do_format_files` | دالة |
| `دوك_فورماتر_كلاسيفي_دو_جد_دوكسترينج_بلوكس` | `docformatter.classify.do_find_docstring_blocks` | دالة |
| `دوك_فورماتر_كلاسيفي_يس_اتريبوت_دوكسترينج` | `docformatter.classify.is_attribute_docstring` | دالة |
| `دوك_فورماتر_كلاسيفي_يس_دوكسترينج_عند_نهاية_من_ملف` | `docformatter.classify.is_docstring_at_end_of_file` | دالة |
| `دوك_فورماتر_كلاسيفي_يس_ديفينيتيون_سطر` | `docformatter.classify.is_definition_line` | دالة |
| `دوك_فورماتر_كلاسيفي_يس_سطر_فولوينج_يندينت` | `docformatter.classify.is_line_following_indent` | دالة |
| `دوك_فورماتر_كلاسيفي_يس_ف_نص` | `docformatter.classify.is_f_string` | دالة |
| `دوك_فورماتر_كلاسيفي_يس_فونكتيون_ور_ميثود_دوكسترينج` | `docformatter.classify.is_function_or_method_docstring` | دالة |
| `دوك_فورماتر_كلاسيفي_يس_كلاس_دوكسترينج` | `docformatter.classify.is_class_docstring` | دالة |
| `دوك_فورماتر_كلاسيفي_يس_كلوسينج_كوتيس` | `docformatter.classify.is_closing_quotes` | دالة |
| `دوك_فورماتر_كلاسيفي_يس_كود_سطر` | `docformatter.classify.is_code_line` | دالة |
| `دوك_فورماتر_كلاسيفي_يس_مودول_دوكسترينج` | `docformatter.classify.is_module_docstring` | دالة |
| `دوك_فورماتر_كلاسيفي_يس_نص_فاريابل` | `docformatter.classify.is_string_variable` | دالة |
| `دوك_فورماتر_كلاسيفي_يس_نيستيد_ديفينيتيون_سطر` | `docformatter.classify.is_nested_definition_line` | دالة |
| `دوك_فورماتر_كلاسيفي_يس_نيولين_كونتينواتيون` | `docformatter.classify.is_newline_continuation` | دالة |
| `دوك_فورماتر_كلاسيفي_يس_ينلين_كومينت` | `docformatter.classify.is_inline_comment` | دالة |
| `دوك_فورماتر_كونفيجوراتيون_كونفيجوراتير` | `docformatter.configuration.Configurater` | دالة |
| `دوك_فورماتر_كونفيجوراتيون_كونفيجوراتير_دو_بارس_ارجومينتس` | `docformatter.configuration.Configurater.do_parse_arguments` | دالة |
| `دوك_فورماتر_وتيل_بريفير_فيلد_وفير_ورل` | `docformatter.util.prefer_field_over_url` | دالة |
| `دوك_فورماتر_وتيل_جد_بي_فيليس` | `docformatter.util.find_py_files` | دالة |
| `دوك_فورماتر_وتيل_يس_ين_مدى` | `docformatter.util.is_in_range` | دالة |
| `دوك_فورماتر_وتيل_يملك_كوريكت_طول` | `docformatter.util.has_correct_length` | دالة |
| `دوك_فورماتر_ورابيرس_ديسكريبتيون_دو_أغلق_ديسكريبتيون` | `docformatter.wrappers.description.do_close_description` | دالة |
| `دوك_فورماتر_ورابيرس_ديسكريبتيون_دو_وراب_ديسكريبتيون` | `docformatter.wrappers.description.do_wrap_description` | دالة |
| `دوك_فورماتر_ورابيرس_سوماري_دو_وراب_سوماري` | `docformatter.wrappers.summary.do_wrap_summary` | دالة |
| `دوك_فورماتر_ورابيرس_سوماري_دو_ونوراب_سوماري` | `docformatter.wrappers.summary.do_unwrap_summary` | دالة |
| `دوك_فورماتر_ورابيرس_فيلدس_دو_وراب_فيلد_ليستس` | `docformatter.wrappers.fields.do_wrap_field_lists` | دالة |
| `دوك_فورماتر_ورابيرس_ورل_دو_وراب_ورلس` | `docformatter.wrappers.url.do_wrap_urls` | دالة |
| `دوك_فورماتر_ينكود_ينكودير` | `docformatter.encode.Encoder` | دالة |
| `دوك_فورماتر_ينكود_ينكودير_دو_افتح_ويث_ينكودينج` | `docformatter.encode.Encoder.do_open_with_encoding` | دالة |
| `دوك_فورماتر_ينكود_ينكودير_دو_جد_نيولين` | `docformatter.encode.Encoder.do_find_newline` | دالة |
| `دوك_فورماتر_ينكود_ينكودير_دو_ديتيكت_ينكودينج` | `docformatter.encode.Encoder.do_detect_encoding` | دالة |
| `دوك_فورماتر_ENUM_REGEX` | `docformatter.ENUM_REGEX` | ثابت |
| `دوك_فورماتر_NUMPY_REGEX` | `docformatter.NUMPY_REGEX` | ثابت |
| `دوك_فورماتر_NUMPY_سيكتيون_REGEX` | `docformatter.NUMPY_SECTION_REGEX` | ثابت |
| `دوك_فورماتر_PY312` | `docformatter.PY312` | ثابت |
| `دوك_فورماتر_REST_ديريكتيف_REGEX` | `docformatter.REST_DIRECTIVE_REGEX` | ثابت |
| `دوك_فورماتر_REST_سيكتيون_REGEX` | `docformatter.REST_SECTION_REGEX` | ثابت |
| `دوك_فورماتر_REST_ينلين_REGEX` | `docformatter.REST_INLINE_REGEX` | ثابت |
| `دوك_فورماتر_URL_REGEX` | `docformatter.URL_REGEX` | ثابت |
| `دوك_فورماتر_URL_SKIP_REGEX` | `docformatter.URL_SKIP_REGEX` | ثابت |
| `دوك_فورماتر_افتراضي_يندينت` | `docformatter.DEFAULT_INDENT` | ثابت |
| `دوك_فورماتر_اليمبيك_REGEX` | `docformatter.ALEMBIC_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_ENUM_REGEX` | `docformatter.patterns.ENUM_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_NUMPY_REGEX` | `docformatter.patterns.NUMPY_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_NUMPY_سيكتيون_REGEX` | `docformatter.patterns.NUMPY_SECTION_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_REST_ديريكتيف_REGEX` | `docformatter.patterns.REST_DIRECTIVE_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_REST_سيكتيون_REGEX` | `docformatter.patterns.REST_SECTION_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_REST_ينلين_REGEX` | `docformatter.patterns.REST_INLINE_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_URL_REGEX` | `docformatter.patterns.URL_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_URL_SKIP_REGEX` | `docformatter.patterns.URL_SKIP_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_اليمبيك_REGEX` | `docformatter.patterns.ALEMBIC_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_بوليت_REGEX` | `docformatter.patterns.BULLET_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_جوجل_REGEX` | `docformatter.patterns.GOOGLE_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_خيار_REGEX` | `docformatter.patterns.OPTION_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_ريست_REST_ديريكتيف_REGEX` | `docformatter.patterns.rest.REST_DIRECTIVE_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_ريست_REST_ينلين_REGEX` | `docformatter.patterns.rest.REST_INLINE_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_سفينكس_REGEX` | `docformatter.patterns.SPHINX_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_فيلدس_NUMPY_REGEX` | `docformatter.patterns.fields.NUMPY_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_فيلدس_جوجل_REGEX` | `docformatter.patterns.fields.GOOGLE_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_فيلدس_سفينكس_REGEX` | `docformatter.patterns.fields.SPHINX_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_فيلدس_يبيتيكست_REGEX` | `docformatter.patterns.fields.EPYTEXT_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_ليتيرال_REGEX` | `docformatter.patterns.LITERAL_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_ليستس_ENUM_REGEX` | `docformatter.patterns.lists.ENUM_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_ليستس_بوليت_REGEX` | `docformatter.patterns.lists.BULLET_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_ليستس_خيار_REGEX` | `docformatter.patterns.lists.OPTION_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_ليستس_هيوريستيك_MIN_LIST_اسبيكت_RATIO` | `docformatter.patterns.lists.HEURISTIC_MIN_LIST_ASPECT_RATIO` | ثابت |
| `دوك_فورماتر_باتيرنس_ميسك_URL_REGEX` | `docformatter.patterns.misc.URL_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_ميسك_ليتيرال_REGEX` | `docformatter.patterns.misc.LITERAL_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_هيديرس_NUMPY_سيكتيون_REGEX` | `docformatter.patterns.headers.NUMPY_SECTION_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_هيديرس_REST_سيكتيون_REGEX` | `docformatter.patterns.headers.REST_SECTION_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_هيديرس_اليمبيك_REGEX` | `docformatter.patterns.headers.ALEMBIC_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_هيوريستيك_MIN_LIST_اسبيكت_RATIO` | `docformatter.patterns.HEURISTIC_MIN_LIST_ASPECT_RATIO` | ثابت |
| `دوك_فورماتر_باتيرنس_ورل_URL_REGEX` | `docformatter.patterns.url.URL_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_ورل_URL_SKIP_REGEX` | `docformatter.patterns.url.URL_SKIP_REGEX` | ثابت |
| `دوك_فورماتر_باتيرنس_يبيتيكست_REGEX` | `docformatter.patterns.EPYTEXT_REGEX` | ثابت |
| `دوك_فورماتر_بوليت_REGEX` | `docformatter.BULLET_REGEX` | ثابت |
| `دوك_فورماتر_جوجل_REGEX` | `docformatter.GOOGLE_REGEX` | ثابت |
| `دوك_فورماتر_خيار_REGEX` | `docformatter.OPTION_REGEX` | ثابت |
| `دوك_فورماتر_سفينكس_REGEX` | `docformatter.SPHINX_REGEX` | ثابت |
| `دوك_فورماتر_كلاسيفي_PY312` | `docformatter.classify.PY312` | ثابت |
| `دوك_فورماتر_كونستانتس_CODE_باتيرن_REGEX` | `docformatter.constants.CODE_PATTERN_REGEX` | ثابت |
| `دوك_فورماتر_كونستانتس_ENUM_REGEX` | `docformatter.constants.ENUM_REGEX` | ثابت |
| `دوك_فورماتر_كونستانتس_NUMPY_REGEX` | `docformatter.constants.NUMPY_REGEX` | ثابت |
| `دوك_فورماتر_كونستانتس_NUMPY_سيكتيون_REGEX` | `docformatter.constants.NUMPY_SECTION_REGEX` | ثابت |
| `دوك_فورماتر_كونستانتس_REST_ديريكتيف_REGEX` | `docformatter.constants.REST_DIRECTIVE_REGEX` | ثابت |
| `دوك_فورماتر_كونستانتس_REST_سيكتيون_REGEX` | `docformatter.constants.REST_SECTION_REGEX` | ثابت |
| `دوك_فورماتر_كونستانتس_REST_ينلين_REGEX` | `docformatter.constants.REST_INLINE_REGEX` | ثابت |
| `دوك_فورماتر_كونستانتس_URL_REGEX` | `docformatter.constants.URL_REGEX` | ثابت |
| `دوك_فورماتر_كونستانتس_URL_SKIP_REGEX` | `docformatter.constants.URL_SKIP_REGEX` | ثابت |
| `دوك_فورماتر_كونستانتس_URL_باتيرنس` | `docformatter.constants.URL_PATTERNS` | ثابت |
| `دوك_فورماتر_كونستانتس_افتراضي_يندينت` | `docformatter.constants.DEFAULT_INDENT` | ثابت |
| `دوك_فورماتر_كونستانتس_اليمبيك_REGEX` | `docformatter.constants.ALEMBIC_REGEX` | ثابت |
| `دوك_فورماتر_كونستانتس_بوليت_REGEX` | `docformatter.constants.BULLET_REGEX` | ثابت |
| `دوك_فورماتر_كونستانتس_جوجل_REGEX` | `docformatter.constants.GOOGLE_REGEX` | ثابت |
| `دوك_فورماتر_كونستانتس_خيار_REGEX` | `docformatter.constants.OPTION_REGEX` | ثابت |
| `دوك_فورماتر_كونستانتس_سفينكس_FIELD_باتيرنس` | `docformatter.constants.SPHINX_FIELD_PATTERNS` | ثابت |
| `دوك_فورماتر_كونستانتس_سفينكس_REGEX` | `docformatter.constants.SPHINX_REGEX` | ثابت |
| `دوك_فورماتر_كونستانتس_ليتيرال_REGEX` | `docformatter.constants.LITERAL_REGEX` | ثابت |
| `دوك_فورماتر_كونستانتس_هيوريستيك_MIN_LIST_اسبيكت_RATIO` | `docformatter.constants.HEURISTIC_MIN_LIST_ASPECT_RATIO` | ثابت |
| `دوك_فورماتر_كونستانتس_يبيتيكست_REGEX` | `docformatter.constants.EPYTEXT_REGEX` | ثابت |
| `دوك_فورماتر_ليتيرال_REGEX` | `docformatter.LITERAL_REGEX` | ثابت |
| `دوك_فورماتر_هيوريستيك_MIN_LIST_اسبيكت_RATIO` | `docformatter.HEURISTIC_MIN_LIST_ASPECT_RATIO` | ثابت |
| `دوك_فورماتر_ورابيرس_افتراضي_يندينت` | `docformatter.wrappers.DEFAULT_INDENT` | ثابت |
| `دوك_فورماتر_ورابيرس_فيلدس_افتراضي_يندينت` | `docformatter.wrappers.fields.DEFAULT_INDENT` | ثابت |
| `دوك_فورماتر_يبيتيكست_REGEX` | `docformatter.EPYTEXT_REGEX` | ثابت |
| `دوك_فورماتر_ينكود_ينكودير_CR` | `docformatter.encode.Encoder.CR` | ثابت |
| `دوك_فورماتر_ينكود_ينكودير_CRLF` | `docformatter.encode.Encoder.CRLF` | ثابت |
| `دوك_فورماتر_ينكود_ينكودير_LF` | `docformatter.encode.Encoder.LF` | ثابت |
| `دوك_فورماتر_ينكود_ينكودير_افتراضي_ينكودينج` | `docformatter.encode.Encoder.DEFAULT_ENCODING` | ثابت |
