"""مولّد تلقائياً — مكتبة sqlalchemy_solr لـ APL.

مكتبة sqlalchemy_solr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqlalchemy_solr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQLALCHEMY_SOLR_FUNCS = {
    "سيكوال_سولر_أساس_سولر_دياليكت": "sqlalchemy_solr.base.SolrDialect",
    "سيكوال_سولر_أساس_سولر_دياليكت_جلب_بك_كونسترينت": "sqlalchemy_solr.base.SolrDialect.get_pk_constraint",
    "سيكوال_سولر_أساس_سولر_دياليكت_جلب_بيانات_نوع": "sqlalchemy_solr.base.SolrDialect.get_data_type",
    "سيكوال_سولر_أساس_سولر_دياليكت_جلب_ستشيما_ناميس": "sqlalchemy_solr.base.SolrDialect.get_schema_names",
    "سيكوال_سولر_أساس_سولر_دياليكت_جلب_عرض_ناميس": "sqlalchemy_solr.base.SolrDialect.get_view_names",
    "سيكوال_سولر_أساس_سولر_دياليكت_جلب_فوريجن_مفاتيح": "sqlalchemy_solr.base.SolrDialect.get_foreign_keys",
    "سيكوال_سولر_أساس_سولر_دياليكت_جلب_ينديكسيس": "sqlalchemy_solr.base.SolrDialect.get_indexes",
    "سيكوال_سولر_أساس_سولر_دياليكت_دبابي": "sqlalchemy_solr.base.SolrDialect.dbapi",
    "سيكوال_سولر_أساس_سولر_دياليكت_دو_رولباك": "sqlalchemy_solr.base.SolrDialect.do_rollback",
    "سيكوال_سولر_أساس_سولر_دياليكت_وبجيكت_اس_قاموس": "sqlalchemy_solr.base.SolrDialect.object_as_dict",
    "سيكوال_سولر_أساس_سولر_دياليكت_يملك_تابل": "sqlalchemy_solr.base.SolrDialect.has_table",
    "سيكوال_سولر_أساس_سولر_كومبيلير": "sqlalchemy_solr.base.SolrCompiler",
    "سيكوال_سولر_أساس_سولر_كومبيلير_افتراضي_فروم": "sqlalchemy_solr.base.SolrCompiler.default_from",
    "سيكوال_سولر_أساس_سولر_كومبيلير_تاريخ_ووقت_نص": "sqlalchemy_solr.base.SolrCompiler.datetime_str",
    "سيكوال_سولر_أساس_سولر_كومبيلير_فيسيت_اري": "sqlalchemy_solr.base.SolrCompiler.visit_array",
    "سيكوال_سولر_أساس_سولر_كومبيلير_فيسيت_بيناري": "sqlalchemy_solr.base.SolrCompiler.visit_binary",
    "سيكوال_سولر_أساس_سولر_كومبيلير_فيسيت_كلاوسيليست": "sqlalchemy_solr.base.SolrCompiler.visit_clauselist",
    "سيكوال_سولر_أساس_سولر_كومبيلير_فيسيت_نوت_يليك_وب_بيناري": "sqlalchemy_solr.base.SolrCompiler.visit_not_ilike_op_binary",
    "سيكوال_سولر_أساس_سولر_كومبيلير_فيسيت_يليك_وب_بيناري": "sqlalchemy_solr.base.SolrCompiler.visit_ilike_op_binary",
    "سيكوال_سولر_أساس_سولر_كومبيلير_ونيسكاب_كولون": "sqlalchemy_solr.base.SolrCompiler.unescape_colon",
    "سيكوال_سولر_أساس_سولر_يدينتيفير_بريبارير": "sqlalchemy_solr.base.SolrIdentifierPreparer",
    "سيكوال_سولر_أساس_سولر_يدينتيفير_بريبارير_ستشيما_فور_وبجيكت": "sqlalchemy_solr.base.SolrIdentifierPreparer.schema_for_object",
    "سيكوال_سولر_سولر_نوع_كومبيلير_سولر_نوع_كومبيلير": "sqlalchemy_solr.solr_type_compiler.SolrTypeCompiler",
    "سيكوال_سولر_سولر_نوع_كومبيلير_سولر_نوع_كومبيلير_فيسيت_ARRAY": "sqlalchemy_solr.solr_type_compiler.SolrTypeCompiler.visit_ARRAY",
    "سيكوال_سولر_سولردبابي_ابي_يكسيبتيونس_اوثينتيكاتيون_خطأ": "sqlalchemy_solr.solrdbapi.api_exceptions.AuthenticationError",
    "سيكوال_سولر_سولردبابي_ابي_يكسيبتيونس_بروجرامينج_خطأ": "sqlalchemy_solr.solrdbapi.api_exceptions.ProgrammingError",
    "سيكوال_سولر_سولردبابي_ابي_يكسيبتيونس_بيانات_خطأ": "sqlalchemy_solr.solrdbapi.api_exceptions.DataError",
    "سيكوال_سولر_سولردبابي_ابي_يكسيبتيونس_خطأ": "sqlalchemy_solr.solrdbapi.api_exceptions.Error",
    "سيكوال_سولر_سولردبابي_ابي_يكسيبتيونس_داتاباس_HTTP_خطأ": "sqlalchemy_solr.solrdbapi.api_exceptions.DatabaseHTTPError",
    "سيكوال_سولر_سولردبابي_ابي_يكسيبتيونس_داتاباس_خطأ": "sqlalchemy_solr.solrdbapi.api_exceptions.DatabaseError",
    "سيكوال_سولر_سولردبابي_ابي_يكسيبتيونس_كورسور_كلوسيد_استثناء": "sqlalchemy_solr.solrdbapi.api_exceptions.CursorClosedException",
    "سيكوال_سولر_سولردبابي_ابي_يكسيبتيونس_كونيكتيون_كلوسيد_استثناء": "sqlalchemy_solr.solrdbapi.api_exceptions.ConnectionClosedException",
    "سيكوال_سولر_سولردبابي_ابي_يكسيبتيونس_وبيراتيونال_خطأ": "sqlalchemy_solr.solrdbapi.api_exceptions.OperationalError",
    "سيكوال_سولر_سولردبابي_ابي_يكسيبتيونس_ونينيتياليزيد_نتيجة_ضبط_خطأ": "sqlalchemy_solr.solrdbapi.api_exceptions.UninitializedResultSetError",
    "سيكوال_سولر_سولردبابي_ابي_يكسيبتيونس_ينتيجريتي_خطأ": "sqlalchemy_solr.solrdbapi.api_exceptions.IntegrityError",
    "سيكوال_سولر_سولردبابي_ابي_يكسيبتيونس_ينتيرنال_خطأ": "sqlalchemy_solr.solrdbapi.api_exceptions.InternalError",
    "سيكوال_سولر_سولردبابي_اري_ARRAY": "sqlalchemy_solr.solrdbapi.array.ARRAY",
    "سيكوال_سولر_سولردبابي_اري_ARRAY_بيند_بروسيسور": "sqlalchemy_solr.solrdbapi.array.ARRAY.bind_processor",
    "سيكوال_سولر_سولردبابي_اري_ARRAY_جلب_كول_سبيك": "sqlalchemy_solr.solrdbapi.array.ARRAY.get_col_spec",
    "سيكوال_سولر_سولردبابي_اري_ARRAY_نتيجة_بروسيسور": "sqlalchemy_solr.solrdbapi.array.ARRAY.result_processor",
    "سيكوال_سولر_سولردبابي_سولر_ريفليكت_سولر_تابل_ريفليكتيون": "sqlalchemy_solr.solrdbapi.solr_reflect.SolrTableReflection",
    "سيكوال_سولر_سولردبابي_سولر_ريفليكت_سولر_تابل_ريفليكتيون_ريفليكت_كولومن_أنواع": "sqlalchemy_solr.solrdbapi.solr_reflect.SolrTableReflection.reflect_column_types",
    "سيكوال_سولر_سولردبابي_سولر_ريفليكت_سولر_تابل_ريفليكتيون_ونكوت": "sqlalchemy_solr.solrdbapi.solr_reflect.SolrTableReflection.unquote",
    "سيكوال_سولر_سولردبابي_سولر_ريفليكت_سولر_تابل_ريفليكتيون_يكستراكت_تابل_يدينتيفيرس": "sqlalchemy_solr.solrdbapi.solr_reflect.SolrTableReflection.extract_table_identifiers",
    "سيكوال_سولر_سولردبابي_سولر_ريفليكت_سولر_تابل_ريفليكتيون_يكستراكت_تابليس": "sqlalchemy_solr.solrdbapi.solr_reflect.SolrTableReflection.extract_tables",
    "سيكوال_سولر_سولردبابي_سولر_ريفليكت_سولر_تابل_ريفليكتيون_يكستراكت_فروم_جزء": "sqlalchemy_solr.solrdbapi.solr_reflect.SolrTableReflection.extract_from_part",
    "سيكوال_سولر_سولردبابي_سولر_ريفليكت_سولر_تابل_ريفليكتيون_ينفير_كولومن_نوع": "sqlalchemy_solr.solrdbapi.solr_reflect.SolrTableReflection.infer_column_type",
    "سيكوال_سولر_ميساج_فورماتير_ميساج_فورماتير": "sqlalchemy_solr.message_formatter.MessageFormatter",
    "سيكوال_سولر_ميساج_فورماتير_ميساج_فورماتير_فورمات": "sqlalchemy_solr.message_formatter.MessageFormatter.format",
    "سيكوال_سولر_هتب_سولر_دياليكت_هتب": "sqlalchemy_solr.http.SolrDialect_http",
    "سيكوال_سولر_هتب_سولر_دياليكت_هتب_إنشاء_كونيكت_ارجس": "sqlalchemy_solr.http.SolrDialect_http.create_connect_args",
    "سيكوال_سولر_هتب_سولر_دياليكت_هتب_جلب_تابل_ناميس": "sqlalchemy_solr.http.SolrDialect_http.get_table_names",
    "سيكوال_سولر_هتب_سولر_دياليكت_هتب_جلب_فريد_كولومنس": "sqlalchemy_solr.http.SolrDialect_http.get_unique_columns",
    "سيكوال_سولر_هتب_سولر_دياليكت_هتب_جلب_كولومنس": "sqlalchemy_solr.http.SolrDialect_http.get_columns",
    "سيكوال_سولر_هتب_سولر_دياليكت_هتب_عند_كونيكت_ورل": "sqlalchemy_solr.http.SolrDialect_http.on_connect_url",
}

SQLALCHEMY_SOLR_CONSTS = {
    "سيكوال_سولر_ديفاولتس_PORT": "sqlalchemy_solr.defaults.PORT",
    "سيكوال_سولر_ريليس_أعلام_SOLR_DATE_RANGE_TRANS_ريليس": "sqlalchemy_solr.release_flags.SOLR_DATE_RANGE_TRANS_RELEASE",
}

IMPORT_MODULES = ['sqlalchemy_solr', 'sqlalchemy_solr.base', 'sqlalchemy_solr.defaults', 'sqlalchemy_solr.http', 'sqlalchemy_solr.message_formatter', 'sqlalchemy_solr.release_flags', 'sqlalchemy_solr.solr_type_compiler', 'sqlalchemy_solr.solrdbapi.api_exceptions', 'sqlalchemy_solr.solrdbapi.array', 'sqlalchemy_solr.solrdbapi.solr_reflect']
IMPORT_CHECK = r"(?<![\w.])(?:sqlalchemy_solr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQLALCHEMY_SOLR_HELP = [
    "# sqlalchemy_solr - مكتبة sqlalchemy_solr للغة APL",
]

_SQLALCHEMY_SOLR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqlalchemy_solr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQLALCHEMY_SOLR_CONSTS:
        return SQLALCHEMY_SOLR_CONSTS[word]
    if word in SQLALCHEMY_SOLR_FUNCS:
        return SQLALCHEMY_SOLR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQLALCHEMY_SOLR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQLALCHEMY_SOLR_TOKEN.sub(_sqlalchemy_solr_replace, text)
