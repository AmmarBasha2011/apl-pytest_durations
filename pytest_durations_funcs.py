"""مولّد تلقائياً — مكتبة pytest_durations لـ APL.

مكتبة pytest_durations للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_durations، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_DURATIONS_FUNCS = {
    "بيتيست_دوراتيونس_أنواع_بارس_كاتيجوريس": "pytest_durations.types.parse_categories",
    "بيتيست_دوراتيونس_أنواع_بارس_كولومنس": "pytest_durations.types.parse_columns",
    "بيتيست_دوراتيونس_أنواع_جمّع_حسب": "pytest_durations.types.GroupBy",
    "بيتيست_دوراتيونس_أنواع_كاتيجوري": "pytest_durations.types.Category",
    "بيتيست_دوراتيونس_أنواع_كاتيجوري_ميتا": "pytest_durations.types.CategoryMeta",
    "بيتيست_دوراتيونس_أنواع_نص_ينوم": "pytest_durations.types.StrEnum",
    "بيتيست_دوراتيونس_أنواع_وقت_فورمات": "pytest_durations.types.TimeFormat",
    "بيتيست_دوراتيونس_باسيلين_باسيلين_تشانج_T": "pytest_durations.baseline.BaselineChangeT",
    "بيتيست_دوراتيونس_باسيلين_بويلد_باسيلين": "pytest_durations.baseline.build_baseline",
    "بيتيست_دوراتيونس_باسيلين_جيثوب_وارنينج_كوماند": "pytest_durations.baseline.github_warning_command",
    "بيتيست_دوراتيونس_باسيلين_جيثوب_يسكاب_بروبيرتي": "pytest_durations.baseline.github_escape_property",
    "بيتيست_دوراتيونس_باسيلين_جيثوب_يسكاب_ميساج": "pytest_durations.baseline.github_escape_message",
    "بيتيست_دوراتيونس_باسيلين_حمّل_باسيلين": "pytest_durations.baseline.load_baseline",
    "بيتيست_دوراتيونس_باسيلين_ريندير_كومباريسون": "pytest_durations.baseline.render_comparison",
    "بيتيست_دوراتيونس_باسيلين_ساف_باسيلين": "pytest_durations.baseline.save_baseline",
    "بيتيست_دوراتيونس_باسيلين_كومبار_باسيلين": "pytest_durations.baseline.compare_baseline",
    "بيتيست_دوراتيونس_بلوجين_بيتيست_دوراتيون_بلوجين": "pytest_durations.plugin.PytestDurationPlugin",
    "بيتيست_دوراتيونس_بلوجين_بيتيست_دوراتيون_بلوجين_بيتيست_تيرمينال_سوماري": "pytest_durations.plugin.PytestDurationPlugin.pytest_terminal_summary",
    "بيتيست_دوراتيونس_بلوجين_بيتيست_دوراتيون_بلوجين_بيتيست_رونتيست_استدعاء": "pytest_durations.plugin.PytestDurationPlugin.pytest_runtest_call",
    "بيتيست_دوراتيونس_بلوجين_بيتيست_دوراتيون_بلوجين_بيتيست_رونتيست_تيردون": "pytest_durations.plugin.PytestDurationPlugin.pytest_runtest_teardown",
    "بيتيست_دوراتيونس_بلوجين_بيتيست_دوراتيون_بلوجين_بيتيست_رونتيست_سيتوب": "pytest_durations.plugin.PytestDurationPlugin.pytest_runtest_setup",
    "بيتيست_دوراتيونس_بلوجين_بيتيست_دوراتيون_بلوجين_بيتيست_فيكستور_بوست_فيناليزير": "pytest_durations.plugin.PytestDurationPlugin.pytest_fixture_post_finalizer",
    "بيتيست_دوراتيونس_بلوجين_بيتيست_دوراتيون_بلوجين_بيتيست_فيكستور_سيتوب": "pytest_durations.plugin.PytestDurationPlugin.pytest_fixture_setup",
    "بيتيست_دوراتيونس_بلوجين_بيتيست_دوراتيون_بلوجين_بيتيست_كوليكتيون_فينيش": "pytest_durations.plugin.PytestDurationPlugin.pytest_collection_finish",
    "بيتيست_دوراتيونس_تيكير_جلب_كورينت_تيكس": "pytest_durations.ticker.get_current_ticks",
    "بيتيست_دوراتيونس_تيكير_مونوتونيك_يمبل": "pytest_durations.ticker.monotonic_impl",
    "بيتيست_دوراتيونس_جسون_يكسبورتير_بويلد_جسون_بيانات": "pytest_durations.json_exporter.build_json_data",
    "بيتيست_دوراتيونس_جسون_يكسبورتير_يكسبورت_جسون": "pytest_durations.json_exporter.export_json",
    "بيتيست_دوراتيونس_خيارات_بيتيست_ادوبتيون": "pytest_durations.options.pytest_addoption",
    "بيتيست_دوراتيونس_خيارات_بيتيست_كونفيجور": "pytest_durations.options.pytest_configure",
    "بيتيست_دوراتيونس_ريبورتينج_جلب_ريبورت_أقصى_ويدثس": "pytest_durations.reporting.get_report_max_widths",
    "بيتيست_دوراتيونس_ريبورتينج_جلب_ريبورت_روس": "pytest_durations.reporting.get_report_rows",
    "بيتيست_دوراتيونس_ريبورتينج_جلب_سيليكتيد_أقصى_ويدثس": "pytest_durations.reporting.get_selected_max_widths",
    "بيتيست_دوراتيونس_ريبورتينج_ريبورت_رو_T": "pytest_durations.reporting.ReportRowT",
    "بيتيست_دوراتيونس_ريبورتينج_ريبورت_رو_T_جلب_هيدير": "pytest_durations.reporting.ReportRowT.get_header",
    "بيتيست_دوراتيونس_ريبورتينج_ريبورت_رو_T_فروم_وقت_قيمة": "pytest_durations.reporting.ReportRowT.from_time_value",
    "بيتيست_دوراتيونس_ريبورتينج_ريبورت_كولومن_فيلدس": "pytest_durations.reporting.report_column_fields",
    "بيتيست_دوراتيونس_ريبورتينج_ريسولف_وقت_فورمات": "pytest_durations.reporting.resolve_time_format",
    "بيتيست_دوراتيونس_ريبورتينج_فورمات_ثوانٍ_شورت": "pytest_durations.reporting.format_seconds_short",
    "بيتيست_دوراتيونس_ريبورتينج_فورمات_ثوانٍ_كلوك": "pytest_durations.reporting.format_seconds_clock",
    "بيتيست_دوراتيونس_ريبورتينج_وقت_قيم_T": "pytest_durations.reporting.TimeValuesT",
    "بيتيست_دوراتيونس_ريبورتينج_وقت_قيم_T_جلب_جراند_إجمالي": "pytest_durations.reporting.TimeValuesT.get_grand_total",
    "بيتيست_دوراتيونس_ريبورتينج_وقت_قيم_T_فروم_تيميس": "pytest_durations.reporting.TimeValuesT.from_times",
    "بيتيست_دوراتيونس_ريبورتينج_وقت_قيمة_جراند_T": "pytest_durations.reporting.TimeValueGrandT",
    "بيتيست_دوراتيونس_كسديست_بيتيست_دوراتيون_كسديست_ميكسين": "pytest_durations.xdist.PytestDurationXdistMixin",
    "بيتيست_دوراتيونس_كسديست_بيتيست_دوراتيون_كسديست_ميكسين_بيتيست_تيستنوديدون": "pytest_durations.xdist.PytestDurationXdistMixin.pytest_testnodedown",
    "بيتيست_دوراتيونس_كسديست_بيتيست_دوراتيون_كسديست_ميكسين_بيتيست_سيسيونفينيش": "pytest_durations.xdist.PytestDurationXdistMixin.pytest_sessionfinish",
    "بيتيست_دوراتيونس_كسديست_حمّل_ميسوريمينتس": "pytest_durations.xdist.load_measurements",
    "بيتيست_دوراتيونس_كسديست_فرّغ_ميسوريمينتس": "pytest_durations.xdist.dump_measurements",
    "بيتيست_دوراتيونس_ميسور_ميسور_دوراتيون": "pytest_durations.measure.MeasureDuration",
    "بيتيست_دوراتيونس_هيلبيرس_جلب_تيست_مفتاح": "pytest_durations.helpers.get_test_key",
    "بيتيست_دوراتيونس_هيلبيرس_جلب_فيكستور_مفتاح": "pytest_durations.helpers.get_fixture_key",
    "بيتيست_دوراتيونس_هيلبيرس_جلب_مجمّع_ميسوريمينتس": "pytest_durations.helpers.get_grouped_measurements",
    "بيتيست_دوراتيونس_هيلبيرس_هل_شاريد_فيكستور": "pytest_durations.helpers.is_shared_fixture",
}

PYTEST_DURATIONS_CONSTS = {
    "بيتيست_دوراتيونس_أنواع_جمّع_حسب_CLASS": "pytest_durations.types.GroupBy.CLASS",
    "بيتيست_دوراتيونس_أنواع_جمّع_حسب_NONE": "pytest_durations.types.GroupBy.NONE",
    "بيتيست_دوراتيونس_أنواع_جمّع_حسب_فونكتيون": "pytest_durations.types.GroupBy.FUNCTION",
    "بيتيست_دوراتيونس_أنواع_جمّع_حسب_ليجاسي": "pytest_durations.types.GroupBy.LEGACY",
    "بيتيست_دوراتيونس_أنواع_جمّع_حسب_مودول": "pytest_durations.types.GroupBy.MODULE",
    "بيتيست_دوراتيونس_أنواع_كاتيجوري_TEST_CALL": "pytest_durations.types.Category.TEST_CALL",
    "بيتيست_دوراتيونس_أنواع_كاتيجوري_TEST_SETUP": "pytest_durations.types.Category.TEST_SETUP",
    "بيتيست_دوراتيونس_أنواع_كاتيجوري_TEST_تيردون": "pytest_durations.types.Category.TEST_TEARDOWN",
    "بيتيست_دوراتيونس_أنواع_كاتيجوري_فيكستور_SETUP": "pytest_durations.types.Category.FIXTURE_SETUP",
    "بيتيست_دوراتيونس_أنواع_وقت_فورمات_AUTO": "pytest_durations.types.TimeFormat.AUTO",
    "بيتيست_دوراتيونس_أنواع_وقت_فورمات_CLOCK": "pytest_durations.types.TimeFormat.CLOCK",
    "بيتيست_دوراتيونس_أنواع_وقت_فورمات_SHORT": "pytest_durations.types.TimeFormat.SHORT",
    "بيتيست_دوراتيونس_باسيلين_MIN_باسيلين_CALLS": "pytest_durations.baseline.MIN_BASELINE_CALLS",
    "بيتيست_دوراتيونس_باسيلين_SUM_متري_ENTRY_KEY": "pytest_durations.baseline.SUM_METRIC_ENTRY_KEY",
    "بيتيست_دوراتيونس_باسيلين_SUM_متري_FIELD": "pytest_durations.baseline.SUM_METRIC_FIELD",
    "بيتيست_دوراتيونس_باسيلين_TYPE_تشيكينج": "pytest_durations.baseline.TYPE_CHECKING",
    "بيتيست_دوراتيونس_باسيلين_افتراضي_باسيلين_فيلينام": "pytest_durations.baseline.DEFAULT_BASELINE_FILENAME",
    "بيتيست_دوراتيونس_باسيلين_باسيلين_فيرسيون": "pytest_durations.baseline.BASELINE_VERSION",
    "بيتيست_دوراتيونس_باسيلين_تشانج_ثريشولد_PCT": "pytest_durations.baseline.CHANGE_THRESHOLD_PCT",
    "بيتيست_دوراتيونس_بلوجين_TYPE_تشيكينج": "pytest_durations.plugin.TYPE_CHECKING",
    "بيتيست_دوراتيونس_بلوجين_افتراضي_باسيلين_فيلينام": "pytest_durations.plugin.DEFAULT_BASELINE_FILENAME",
    "بيتيست_دوراتيونس_بلوجين_افتراضي_نتيجة_LOG": "pytest_durations.plugin.DEFAULT_RESULT_LOG",
    "بيتيست_دوراتيونس_بلوجين_تشانج_ثريشولد_PCT": "pytest_durations.plugin.CHANGE_THRESHOLD_PCT",
    "بيتيست_دوراتيونس_جسون_يكسبورتير_TYPE_تشيكينج": "pytest_durations.json_exporter.TYPE_CHECKING",
    "بيتيست_دوراتيونس_خيارات_TYPE_تشيكينج": "pytest_durations.options.TYPE_CHECKING",
    "بيتيست_دوراتيونس_خيارات_افتراضي_GROUP_BY": "pytest_durations.options.DEFAULT_GROUP_BY",
    "بيتيست_دوراتيونس_خيارات_افتراضي_TIME_فورمات": "pytest_durations.options.DEFAULT_TIME_FORMAT",
    "بيتيست_دوراتيونس_خيارات_افتراضي_باسيلين_فيلينام": "pytest_durations.options.DEFAULT_BASELINE_FILENAME",
    "بيتيست_دوراتيونس_خيارات_افتراضي_دوراتيونس": "pytest_durations.options.DEFAULT_DURATIONS",
    "بيتيست_دوراتيونس_خيارات_افتراضي_دوراتيونس_MIN": "pytest_durations.options.DEFAULT_DURATIONS_MIN",
    "بيتيست_دوراتيونس_خيارات_افتراضي_نتيجة_LOG": "pytest_durations.options.DEFAULT_RESULT_LOG",
    "بيتيست_دوراتيونس_كسديست_TYPE_تشيكينج": "pytest_durations.xdist.TYPE_CHECKING",
    "بيتيست_دوراتيونس_هيلبيرس_TYPE_تشيكينج": "pytest_durations.helpers.TYPE_CHECKING",
}

IMPORT_MODULES = ['pytest_durations', 'pytest_durations.baseline', 'pytest_durations.helpers', 'pytest_durations.json_exporter', 'pytest_durations.measure', 'pytest_durations.options', 'pytest_durations.plugin', 'pytest_durations.reporting', 'pytest_durations.ticker', 'pytest_durations.types', 'pytest_durations.xdist']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_durations)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_DURATIONS_HELP = [
    "# pytest_durations - مكتبة pytest_durations للغة APL",
]

_PYTEST_DURATIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_durations_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_DURATIONS_CONSTS:
        return PYTEST_DURATIONS_CONSTS[word]
    if word in PYTEST_DURATIONS_FUNCS:
        return PYTEST_DURATIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_DURATIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_DURATIONS_TOKEN.sub(_pytest_durations_replace, text)
