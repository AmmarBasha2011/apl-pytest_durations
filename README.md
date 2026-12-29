Last updated: 2026-12-07

# مكتبة pytest_durations للغة APL

مكتبة pytest_durations للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytest_durations`.

## التثبيت

```
عمار مكتبة تحميل pytest_durations
```

أو من داخل مشروعك:

```apl
استورد pytest_durations
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytest_durations`، فلازم تكون متسطبة:

```
pip install pytest-durations
```

## الكلمات اللي بتضيفها

**87 عنصراً عربياً** (الدوال: 54، الثوابت: 33).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتيست_دوراتيونس_أنواع_بارس_كاتيجوريس` | `pytest_durations.types.parse_categories` | دالة |
| `بيتيست_دوراتيونس_أنواع_بارس_كولومنس` | `pytest_durations.types.parse_columns` | دالة |
| `بيتيست_دوراتيونس_أنواع_جمّع_حسب` | `pytest_durations.types.GroupBy` | دالة |
| `بيتيست_دوراتيونس_أنواع_كاتيجوري` | `pytest_durations.types.Category` | دالة |
| `بيتيست_دوراتيونس_أنواع_كاتيجوري_ميتا` | `pytest_durations.types.CategoryMeta` | دالة |
| `بيتيست_دوراتيونس_أنواع_نص_ينوم` | `pytest_durations.types.StrEnum` | دالة |
| `بيتيست_دوراتيونس_أنواع_وقت_فورمات` | `pytest_durations.types.TimeFormat` | دالة |
| `بيتيست_دوراتيونس_باسيلين_باسيلين_تشانج_T` | `pytest_durations.baseline.BaselineChangeT` | دالة |
| `بيتيست_دوراتيونس_باسيلين_بويلد_باسيلين` | `pytest_durations.baseline.build_baseline` | دالة |
| `بيتيست_دوراتيونس_باسيلين_جيثوب_وارنينج_كوماند` | `pytest_durations.baseline.github_warning_command` | دالة |
| `بيتيست_دوراتيونس_باسيلين_جيثوب_يسكاب_بروبيرتي` | `pytest_durations.baseline.github_escape_property` | دالة |
| `بيتيست_دوراتيونس_باسيلين_جيثوب_يسكاب_ميساج` | `pytest_durations.baseline.github_escape_message` | دالة |
| `بيتيست_دوراتيونس_باسيلين_حمّل_باسيلين` | `pytest_durations.baseline.load_baseline` | دالة |
| `بيتيست_دوراتيونس_باسيلين_ريندير_كومباريسون` | `pytest_durations.baseline.render_comparison` | دالة |
| `بيتيست_دوراتيونس_باسيلين_ساف_باسيلين` | `pytest_durations.baseline.save_baseline` | دالة |
| `بيتيست_دوراتيونس_باسيلين_كومبار_باسيلين` | `pytest_durations.baseline.compare_baseline` | دالة |
| `بيتيست_دوراتيونس_بلوجين_بيتيست_دوراتيون_بلوجين` | `pytest_durations.plugin.PytestDurationPlugin` | دالة |
| `بيتيست_دوراتيونس_بلوجين_بيتيست_دوراتيون_بلوجين_بيتيست_تيرمينال_سوماري` | `pytest_durations.plugin.PytestDurationPlugin.pytest_terminal_summary` | دالة |
| `بيتيست_دوراتيونس_بلوجين_بيتيست_دوراتيون_بلوجين_بيتيست_رونتيست_استدعاء` | `pytest_durations.plugin.PytestDurationPlugin.pytest_runtest_call` | دالة |
| `بيتيست_دوراتيونس_بلوجين_بيتيست_دوراتيون_بلوجين_بيتيست_رونتيست_تيردون` | `pytest_durations.plugin.PytestDurationPlugin.pytest_runtest_teardown` | دالة |
| `بيتيست_دوراتيونس_بلوجين_بيتيست_دوراتيون_بلوجين_بيتيست_رونتيست_سيتوب` | `pytest_durations.plugin.PytestDurationPlugin.pytest_runtest_setup` | دالة |
| `بيتيست_دوراتيونس_بلوجين_بيتيست_دوراتيون_بلوجين_بيتيست_فيكستور_بوست_فيناليزير` | `pytest_durations.plugin.PytestDurationPlugin.pytest_fixture_post_finalizer` | دالة |
| `بيتيست_دوراتيونس_بلوجين_بيتيست_دوراتيون_بلوجين_بيتيست_فيكستور_سيتوب` | `pytest_durations.plugin.PytestDurationPlugin.pytest_fixture_setup` | دالة |
| `بيتيست_دوراتيونس_بلوجين_بيتيست_دوراتيون_بلوجين_بيتيست_كوليكتيون_فينيش` | `pytest_durations.plugin.PytestDurationPlugin.pytest_collection_finish` | دالة |
| `بيتيست_دوراتيونس_تيكير_جلب_كورينت_تيكس` | `pytest_durations.ticker.get_current_ticks` | دالة |
| `بيتيست_دوراتيونس_تيكير_مونوتونيك_يمبل` | `pytest_durations.ticker.monotonic_impl` | دالة |
| `بيتيست_دوراتيونس_جسون_يكسبورتير_بويلد_جسون_بيانات` | `pytest_durations.json_exporter.build_json_data` | دالة |
| `بيتيست_دوراتيونس_جسون_يكسبورتير_يكسبورت_جسون` | `pytest_durations.json_exporter.export_json` | دالة |
| `بيتيست_دوراتيونس_خيارات_بيتيست_ادوبتيون` | `pytest_durations.options.pytest_addoption` | دالة |
| `بيتيست_دوراتيونس_خيارات_بيتيست_كونفيجور` | `pytest_durations.options.pytest_configure` | دالة |
| `بيتيست_دوراتيونس_ريبورتينج_جلب_ريبورت_أقصى_ويدثس` | `pytest_durations.reporting.get_report_max_widths` | دالة |
| `بيتيست_دوراتيونس_ريبورتينج_جلب_ريبورت_روس` | `pytest_durations.reporting.get_report_rows` | دالة |
| `بيتيست_دوراتيونس_ريبورتينج_جلب_سيليكتيد_أقصى_ويدثس` | `pytest_durations.reporting.get_selected_max_widths` | دالة |
| `بيتيست_دوراتيونس_ريبورتينج_ريبورت_رو_T` | `pytest_durations.reporting.ReportRowT` | دالة |
| `بيتيست_دوراتيونس_ريبورتينج_ريبورت_رو_T_جلب_هيدير` | `pytest_durations.reporting.ReportRowT.get_header` | دالة |
| `بيتيست_دوراتيونس_ريبورتينج_ريبورت_رو_T_فروم_وقت_قيمة` | `pytest_durations.reporting.ReportRowT.from_time_value` | دالة |
| `بيتيست_دوراتيونس_ريبورتينج_ريبورت_كولومن_فيلدس` | `pytest_durations.reporting.report_column_fields` | دالة |
| `بيتيست_دوراتيونس_ريبورتينج_ريسولف_وقت_فورمات` | `pytest_durations.reporting.resolve_time_format` | دالة |
| `بيتيست_دوراتيونس_ريبورتينج_فورمات_ثوانٍ_شورت` | `pytest_durations.reporting.format_seconds_short` | دالة |
| `بيتيست_دوراتيونس_ريبورتينج_فورمات_ثوانٍ_كلوك` | `pytest_durations.reporting.format_seconds_clock` | دالة |
| `بيتيست_دوراتيونس_ريبورتينج_وقت_قيم_T` | `pytest_durations.reporting.TimeValuesT` | دالة |
| `بيتيست_دوراتيونس_ريبورتينج_وقت_قيم_T_جلب_جراند_إجمالي` | `pytest_durations.reporting.TimeValuesT.get_grand_total` | دالة |
| `بيتيست_دوراتيونس_ريبورتينج_وقت_قيم_T_فروم_تيميس` | `pytest_durations.reporting.TimeValuesT.from_times` | دالة |
| `بيتيست_دوراتيونس_ريبورتينج_وقت_قيمة_جراند_T` | `pytest_durations.reporting.TimeValueGrandT` | دالة |
| `بيتيست_دوراتيونس_كسديست_بيتيست_دوراتيون_كسديست_ميكسين` | `pytest_durations.xdist.PytestDurationXdistMixin` | دالة |
| `بيتيست_دوراتيونس_كسديست_بيتيست_دوراتيون_كسديست_ميكسين_بيتيست_تيستنوديدون` | `pytest_durations.xdist.PytestDurationXdistMixin.pytest_testnodedown` | دالة |
| `بيتيست_دوراتيونس_كسديست_بيتيست_دوراتيون_كسديست_ميكسين_بيتيست_سيسيونفينيش` | `pytest_durations.xdist.PytestDurationXdistMixin.pytest_sessionfinish` | دالة |
| `بيتيست_دوراتيونس_كسديست_حمّل_ميسوريمينتس` | `pytest_durations.xdist.load_measurements` | دالة |
| `بيتيست_دوراتيونس_كسديست_فرّغ_ميسوريمينتس` | `pytest_durations.xdist.dump_measurements` | دالة |
| `بيتيست_دوراتيونس_ميسور_ميسور_دوراتيون` | `pytest_durations.measure.MeasureDuration` | دالة |
| `بيتيست_دوراتيونس_هيلبيرس_جلب_تيست_مفتاح` | `pytest_durations.helpers.get_test_key` | دالة |
| `بيتيست_دوراتيونس_هيلبيرس_جلب_فيكستور_مفتاح` | `pytest_durations.helpers.get_fixture_key` | دالة |
| `بيتيست_دوراتيونس_هيلبيرس_جلب_مجمّع_ميسوريمينتس` | `pytest_durations.helpers.get_grouped_measurements` | دالة |
| `بيتيست_دوراتيونس_هيلبيرس_هل_شاريد_فيكستور` | `pytest_durations.helpers.is_shared_fixture` | دالة |
| `بيتيست_دوراتيونس_أنواع_جمّع_حسب_CLASS` | `pytest_durations.types.GroupBy.CLASS` | ثابت |
| `بيتيست_دوراتيونس_أنواع_جمّع_حسب_NONE` | `pytest_durations.types.GroupBy.NONE` | ثابت |
| `بيتيست_دوراتيونس_أنواع_جمّع_حسب_فونكتيون` | `pytest_durations.types.GroupBy.FUNCTION` | ثابت |
| `بيتيست_دوراتيونس_أنواع_جمّع_حسب_ليجاسي` | `pytest_durations.types.GroupBy.LEGACY` | ثابت |
| `بيتيست_دوراتيونس_أنواع_جمّع_حسب_مودول` | `pytest_durations.types.GroupBy.MODULE` | ثابت |
| `بيتيست_دوراتيونس_أنواع_كاتيجوري_TEST_CALL` | `pytest_durations.types.Category.TEST_CALL` | ثابت |
| `بيتيست_دوراتيونس_أنواع_كاتيجوري_TEST_SETUP` | `pytest_durations.types.Category.TEST_SETUP` | ثابت |
| `بيتيست_دوراتيونس_أنواع_كاتيجوري_TEST_تيردون` | `pytest_durations.types.Category.TEST_TEARDOWN` | ثابت |
| `بيتيست_دوراتيونس_أنواع_كاتيجوري_فيكستور_SETUP` | `pytest_durations.types.Category.FIXTURE_SETUP` | ثابت |
| `بيتيست_دوراتيونس_أنواع_وقت_فورمات_AUTO` | `pytest_durations.types.TimeFormat.AUTO` | ثابت |
| `بيتيست_دوراتيونس_أنواع_وقت_فورمات_CLOCK` | `pytest_durations.types.TimeFormat.CLOCK` | ثابت |
| `بيتيست_دوراتيونس_أنواع_وقت_فورمات_SHORT` | `pytest_durations.types.TimeFormat.SHORT` | ثابت |
| `بيتيست_دوراتيونس_باسيلين_MIN_باسيلين_CALLS` | `pytest_durations.baseline.MIN_BASELINE_CALLS` | ثابت |
| `بيتيست_دوراتيونس_باسيلين_SUM_متري_ENTRY_KEY` | `pytest_durations.baseline.SUM_METRIC_ENTRY_KEY` | ثابت |
| `بيتيست_دوراتيونس_باسيلين_SUM_متري_FIELD` | `pytest_durations.baseline.SUM_METRIC_FIELD` | ثابت |
| `بيتيست_دوراتيونس_باسيلين_TYPE_تشيكينج` | `pytest_durations.baseline.TYPE_CHECKING` | ثابت |
| `بيتيست_دوراتيونس_باسيلين_افتراضي_باسيلين_فيلينام` | `pytest_durations.baseline.DEFAULT_BASELINE_FILENAME` | ثابت |
| `بيتيست_دوراتيونس_باسيلين_باسيلين_فيرسيون` | `pytest_durations.baseline.BASELINE_VERSION` | ثابت |
| `بيتيست_دوراتيونس_باسيلين_تشانج_ثريشولد_PCT` | `pytest_durations.baseline.CHANGE_THRESHOLD_PCT` | ثابت |
| `بيتيست_دوراتيونس_بلوجين_TYPE_تشيكينج` | `pytest_durations.plugin.TYPE_CHECKING` | ثابت |
| `بيتيست_دوراتيونس_بلوجين_افتراضي_باسيلين_فيلينام` | `pytest_durations.plugin.DEFAULT_BASELINE_FILENAME` | ثابت |
| `بيتيست_دوراتيونس_بلوجين_افتراضي_نتيجة_LOG` | `pytest_durations.plugin.DEFAULT_RESULT_LOG` | ثابت |
| `بيتيست_دوراتيونس_بلوجين_تشانج_ثريشولد_PCT` | `pytest_durations.plugin.CHANGE_THRESHOLD_PCT` | ثابت |
| `بيتيست_دوراتيونس_جسون_يكسبورتير_TYPE_تشيكينج` | `pytest_durations.json_exporter.TYPE_CHECKING` | ثابت |
| `بيتيست_دوراتيونس_خيارات_TYPE_تشيكينج` | `pytest_durations.options.TYPE_CHECKING` | ثابت |
| `بيتيست_دوراتيونس_خيارات_افتراضي_GROUP_BY` | `pytest_durations.options.DEFAULT_GROUP_BY` | ثابت |
| `بيتيست_دوراتيونس_خيارات_افتراضي_TIME_فورمات` | `pytest_durations.options.DEFAULT_TIME_FORMAT` | ثابت |
| `بيتيست_دوراتيونس_خيارات_افتراضي_باسيلين_فيلينام` | `pytest_durations.options.DEFAULT_BASELINE_FILENAME` | ثابت |
| `بيتيست_دوراتيونس_خيارات_افتراضي_دوراتيونس` | `pytest_durations.options.DEFAULT_DURATIONS` | ثابت |
| `بيتيست_دوراتيونس_خيارات_افتراضي_دوراتيونس_MIN` | `pytest_durations.options.DEFAULT_DURATIONS_MIN` | ثابت |
| `بيتيست_دوراتيونس_خيارات_افتراضي_نتيجة_LOG` | `pytest_durations.options.DEFAULT_RESULT_LOG` | ثابت |
| `بيتيست_دوراتيونس_كسديست_TYPE_تشيكينج` | `pytest_durations.xdist.TYPE_CHECKING` | ثابت |
| `بيتيست_دوراتيونس_هيلبيرس_TYPE_تشيكينج` | `pytest_durations.helpers.TYPE_CHECKING` | ثابت |
