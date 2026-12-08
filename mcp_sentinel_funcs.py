"""مولّد تلقائياً — مكتبة mcp_sentinel لـ APL.

مكتبة mcpsentinel للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mcpsentinel، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MCP_SENTINEL_FUNCS = {
    "مكبسينتينيل_إعداد_لودير_حمّل_إعداد": "mcpsentinel.config.loader.load_config",
    "مكبسينتينيل_إعداد_موديلس_MCP_سينتينيل_إعداد": "mcpsentinel.config.models.MCPSentinelConfig",
    "مكبسينتينيل_إعداد_موديلس_ريبورتينج_إعداد": "mcpsentinel.config.models.ReportingConfig",
    "مكبسينتينيل_إعداد_موديلس_ريبورتينج_إعداد_فاليدات_فورماتس": "mcpsentinel.config.models.ReportingConfig.validate_formats",
    "مكبسينتينيل_إعداد_موديلس_ستشيما_نمط_إعداد": "mcpsentinel.config.models.SchemaModeConfig",
    "مكبسينتينيل_إعداد_موديلس_سيرفير_إعداد": "mcpsentinel.config.models.ServerConfig",
    "مكبسينتينيل_إعداد_موديلس_فوز_نمط_إعداد": "mcpsentinel.config.models.FuzzModeConfig",
    "مكبسينتينيل_إعداد_موديلس_يكسيكوتيون_إعداد": "mcpsentinel.config.models.ExecutionConfig",
    "مكبسينتينيل_إعداد_موديلس_يكسيكوتيون_إعداد_فاليدات_كونكورينسي": "mcpsentinel.config.models.ExecutionConfig.validate_concurrency",
    "مكبسينتينيل_إعداد_موديلس_يكسيكوتيون_إعداد_فاليدات_معدل_حد": "mcpsentinel.config.models.ExecutionConfig.validate_rate_limit",
    "مكبسينتينيل_تسجيل_استدعاء_لوجير_استدعاء_لوجير": "mcpsentinel.logging.call_logger.CallLogger",
    "مكبسينتينيل_تسجيل_استدعاء_لوجير_استدعاء_لوجير_ريكورد": "mcpsentinel.logging.call_logger.CallLogger.record",
    "مكبسينتينيل_جينيراتيون_أساس_أساس_جينيراتور": "mcpsentinel.generation.base.BaseGenerator",
    "مكبسينتينيل_جينيراتيون_أساس_أساس_جينيراتور_جينيرات": "mcpsentinel.generation.base.BaseGenerator.generate",
    "مكبسينتينيل_جينيراتيون_بيلودس_ينجيكتيون_بيلود": "mcpsentinel.generation.payloads.InjectionPayload",
    "مكبسينتينيل_جينيراتيون_ستراتيجيس_باونداري_قيمة": "mcpsentinel.generation.strategies.BoundaryValue",
    "مكبسينتينيل_جينيراتيون_ستراتيجيس_قيمة_جينيراتور": "mcpsentinel.generation.strategies.ValueGenerator",
    "مكبسينتينيل_جينيراتيون_ستراتيجيس_قيمة_جينيراتور_باونداري_فيولاتيونس": "mcpsentinel.generation.strategies.ValueGenerator.boundary_violations",
    "مكبسينتينيل_جينيراتيون_ستراتيجيس_قيمة_جينيراتور_سيمانتيك_فوز_بيلودس": "mcpsentinel.generation.strategies.ValueGenerator.semantic_fuzz_payloads",
    "مكبسينتينيل_جينيراتيون_ستراتيجيس_قيمة_جينيراتور_فاليد_باونداريس": "mcpsentinel.generation.strategies.ValueGenerator.valid_boundaries",
    "مكبسينتينيل_جينيراتيون_ستراتيجيس_قيمة_جينيراتور_فاليد_قيم_فول": "mcpsentinel.generation.strategies.ValueGenerator.valid_values_full",
    "مكبسينتينيل_جينيراتيون_ستراتيجيس_قيمة_جينيراتور_فاليد_قيمة": "mcpsentinel.generation.strategies.ValueGenerator.valid_value",
    "مكبسينتينيل_جينيراتيون_ستراتيجيس_قيمة_جينيراتور_ورونج_أنواع": "mcpsentinel.generation.strategies.ValueGenerator.wrong_types",
    "مكبسينتينيل_جينيراتيون_ستراتيجيس_قيمة_جينيراتور_يمبتي_قيم": "mcpsentinel.generation.strategies.ValueGenerator.empty_values",
    "مكبسينتينيل_جينيراتيون_ستراتيجيس_يمبتي_قيمة": "mcpsentinel.generation.strategies.EmptyValue",
    "مكبسينتينيل_جينيراتيون_ستشيما_جين_ستشيما_تيست_جينيراتور": "mcpsentinel.generation.schema_gen.SchemaTestGenerator",
    "مكبسينتينيل_جينيراتيون_ستشيما_جين_ستشيما_تيست_جينيراتور_جينيرات": "mcpsentinel.generation.schema_gen.SchemaTestGenerator.generate",
    "مكبسينتينيل_جينيراتيون_فوز_جين_فوز_تيست_جينيراتور": "mcpsentinel.generation.fuzz_gen.FuzzTestGenerator",
    "مكبسينتينيل_جينيراتيون_فوز_جين_فوز_تيست_جينيراتور_جينيرات": "mcpsentinel.generation.fuzz_gen.FuzzTestGenerator.generate",
    "مكبسينتينيل_ديسكوفيري_اناليزير_تول_اناليزير": "mcpsentinel.discovery.analyzer.ToolAnalyzer",
    "مكبسينتينيل_ديسكوفيري_اناليزير_تول_اناليزير_اناليز": "mcpsentinel.discovery.analyzer.ToolAnalyzer.analyze",
    "مكبسينتينيل_ديسكوفيري_موديلس_بارام_معلومات": "mcpsentinel.discovery.models.ParamInfo",
    "مكبسينتينيل_ديسكوفيري_موديلس_تول_معلومات": "mcpsentinel.discovery.models.ToolInfo",
    "مكبسينتينيل_ريبورتينج_أساس_أساس_ريبورتير": "mcpsentinel.reporting.base.BaseReporter",
    "مكبسينتينيل_ريبورتينج_أساس_أساس_ريبورتير_ريندير": "mcpsentinel.reporting.base.BaseReporter.render",
    "مكبسينتينيل_ريبورتينج_تيرمينال_تيرمينال_ريبورتير": "mcpsentinel.reporting.terminal.TerminalReporter",
    "مكبسينتينيل_ريبورتينج_تيرمينال_تيرمينال_ريبورتير_ريندير": "mcpsentinel.reporting.terminal.TerminalReporter.render",
    "مكبسينتينيل_ريبورتينج_جسون_ريبورتير_جسون_ريبورتير": "mcpsentinel.reporting.json_reporter.JsonReporter",
    "مكبسينتينيل_ريبورتينج_جسون_ريبورتير_جسون_ريبورتير_ريندير": "mcpsentinel.reporting.json_reporter.JsonReporter.render",
    "مكبسينتينيل_ريبورتينج_جونيت_ريبورتير_جونيت_ريبورتير": "mcpsentinel.reporting.junit_reporter.JunitReporter",
    "مكبسينتينيل_ريبورتينج_جونيت_ريبورتير_جونيت_ريبورتير_ريندير": "mcpsentinel.reporting.junit_reporter.JunitReporter.render",
    "مكبسينتينيل_ريبورتينج_هتمل_ريبورتير_هتمل_ريبورتير": "mcpsentinel.reporting.html_reporter.HtmlReporter",
    "مكبسينتينيل_ريبورتينج_هتمل_ريبورتير_هتمل_ريبورتير_ريندير": "mcpsentinel.reporting.html_reporter.HtmlReporter.render",
    "مكبسينتينيل_ريبورتينج_ورتشيستراتور_ريندير_ريبورتس": "mcpsentinel.reporting.orchestrator.render_reports",
    "مكبسينتينيل_كلي_اب_كلي": "mcpsentinel.cli.app.cli",
    "مكبسينتينيل_كلي_اب_مين": "mcpsentinel.cli.app.main",
    "مكبسينتينيل_كلي_ديسكوفير_كمد_ديسكوفير": "mcpsentinel.cli.discover_cmd.discover",
    "مكبسينتينيل_كلي_شغّل_كمد_شغّل": "mcpsentinel.cli.run_cmd.run",
    "مكبسينتينيل_كلي_ينيت_كمد_ينيت": "mcpsentinel.cli.init_cmd.init",
    "مكبسينتينيل_كلينت_سيسيون_MCP_سيسيون_كونتيكست": "mcpsentinel.client.session.MCPSessionContext",
    "مكبسينتينيل_كلينت_سيسيون_افتح_مكب_سيسيون": "mcpsentinel.client.session.open_mcp_session",
    "مكبسينتينيل_كلينت_فاكتوري_إنشاء_ترانسبورت": "mcpsentinel.client.factory.create_transport",
    "مكبسينتينيل_موديلس_تيست_كاس_تيست_كاس": "mcpsentinel.models.test_case.TestCase",
    "مكبسينتينيل_موديلس_تيست_كاس_تيست_كاس_فاليدات_يكسبيكتيد_بيهافيور": "mcpsentinel.models.test_case.TestCase.validate_expected_behavior",
    "مكبسينتينيل_موديلس_تيست_نتيجة_تشيك_نتيجة": "mcpsentinel.models.test_result.CheckResult",
    "مكبسينتينيل_موديلس_تيست_نتيجة_تول_استدعاء_سجل": "mcpsentinel.models.test_result.ToolCallLog",
    "مكبسينتينيل_موديلس_تيست_نتيجة_تيست_نتيجة": "mcpsentinel.models.test_result.TestResult",
    "مكبسينتينيل_موديلس_ريبورت_تول_ريبورت": "mcpsentinel.models.report.ToolReport",
    "مكبسينتينيل_موديلس_ريبورت_تيست_ريبورت": "mcpsentinel.models.report.TestReport",
    "مكبسينتينيل_موديلس_ريبورت_سوماري": "mcpsentinel.models.report.Summary",
    "مكبسينتينيل_موديلس_ريبورت_نمط_سوماري": "mcpsentinel.models.report.ModeSummary",
    "مكبسينتينيل_موديلس_ينومس_ترانسبورت": "mcpsentinel.models.enums.Transport",
    "مكبسينتينيل_موديلس_ينومس_تيست_ستاتوس": "mcpsentinel.models.enums.TestStatus",
    "مكبسينتينيل_موديلس_ينومس_تيست_نمط": "mcpsentinel.models.enums.TestMode",
    "مكبسينتينيل_موديلس_ينومس_سيفيريتي": "mcpsentinel.models.enums.Severity",
    "مكبسينتينيل_موديلس_ينومس_فيلور_كاتيجوري": "mcpsentinel.models.enums.FailureCategory",
    "مكبسينتينيل_موديلس_ينومس_يكسيت_كود": "mcpsentinel.models.enums.ExitCode",
    "مكبسينتينيل_يرورس_MCP_سينتينيل_خطأ": "mcpsentinel.errors.MCPSentinelError",
    "مكبسينتينيل_يرورس_MCP_كونيكتيون_خطأ": "mcpsentinel.errors.MCPConnectionError",
    "مكبسينتينيل_يرورس_إعداد_خطأ": "mcpsentinel.errors.ConfigError",
    "مكبسينتينيل_يرورس_ستشيما_بارس_خطأ": "mcpsentinel.errors.SchemaParseError",
    "مكبسينتينيل_يرورس_سيرفير_ستارتوب_خطأ": "mcpsentinel.errors.ServerStartupError",
    "مكبسينتينيل_يرورس_سيرفير_كراش_خطأ": "mcpsentinel.errors.ServerCrashError",
    "مكبسينتينيل_يرورس_نو_تولس_فاوند_خطأ": "mcpsentinel.errors.NoToolsFoundError",
    "مكبسينتينيل_يرورس_ينيتياليزاتيون_خطأ": "mcpsentinel.errors.InitializationError",
    "مكبسينتينيل_يفالواتيون_أساس_أساس_تشيكير": "mcpsentinel.evaluation.base.BaseChecker",
    "مكبسينتينيل_يفالواتيون_أساس_أساس_تشيكير_تشيك": "mcpsentinel.evaluation.base.BaseChecker.check",
    "مكبسينتينيل_يفالواتيون_ستشيما_تشيكير_ستشيما_تشيكير": "mcpsentinel.evaluation.schema_checker.SchemaChecker",
    "مكبسينتينيل_يفالواتيون_ستشيما_تشيكير_ستشيما_تشيكير_تشيك": "mcpsentinel.evaluation.schema_checker.SchemaChecker.check",
    "مكبسينتينيل_يفالواتيون_فوز_تشيكير_فوز_تشيكير": "mcpsentinel.evaluation.fuzz_checker.FuzzChecker",
    "مكبسينتينيل_يفالواتيون_فوز_تشيكير_فوز_تشيكير_تشيك": "mcpsentinel.evaluation.fuzz_checker.FuzzChecker.check",
    "مكبسينتينيل_يكسيكوتيون_رونير_تيست_رونير": "mcpsentinel.execution.runner.TestRunner",
    "مكبسينتينيل_يكسيكوتيون_رونير_تيست_رونير_شغّل": "mcpsentinel.execution.runner.TestRunner.run",
    "مكبسينتينيل_يكسيكوتيون_يكسيكوتور_تيست_يكسيكوتور": "mcpsentinel.execution.executor.TestExecutor",
    "مكبسينتينيل_يكسيكوتيون_يكسيكوتور_تيست_يكسيكوتور_يكسيكوت": "mcpsentinel.execution.executor.TestExecutor.execute",
}

MCP_SENTINEL_CONSTS = {
    "مكبسينتينيل_تسجيل_استدعاء_لوجير_MAX_ديسبلي_طول": "mcpsentinel.logging.call_logger.MAX_DISPLAY_LENGTH",
    "مكبسينتينيل_تسجيل_استدعاء_لوجير_TYPE_تشيكينج": "mcpsentinel.logging.call_logger.TYPE_CHECKING",
    "مكبسينتينيل_جينيراتيون_أساس_TYPE_تشيكينج": "mcpsentinel.generation.base.TYPE_CHECKING",
    "مكبسينتينيل_جينيراتيون_ستراتيجيس_TYPE_تشيكينج": "mcpsentinel.generation.strategies.TYPE_CHECKING",
    "مكبسينتينيل_جينيراتيون_ستشيما_جين_TYPE_تشيكينج": "mcpsentinel.generation.schema_gen.TYPE_CHECKING",
    "مكبسينتينيل_جينيراتيون_فوز_جين_TYPE_تشيكينج": "mcpsentinel.generation.fuzz_gen.TYPE_CHECKING",
    "مكبسينتينيل_ديسكوفيري_اناليزير_TYPE_تشيكينج": "mcpsentinel.discovery.analyzer.TYPE_CHECKING",
    "مكبسينتينيل_ريبورتينج_أساس_TYPE_تشيكينج": "mcpsentinel.reporting.base.TYPE_CHECKING",
    "مكبسينتينيل_ريبورتينج_تيرمينال_BAR_BG": "mcpsentinel.reporting.terminal.BAR_BG",
    "مكبسينتينيل_ريبورتينج_تيرمينال_BAR_ERR": "mcpsentinel.reporting.terminal.BAR_ERR",
    "مكبسينتينيل_ريبورتينج_تيرمينال_BAR_FAIL": "mcpsentinel.reporting.terminal.BAR_FAIL",
    "مكبسينتينيل_ريبورتينج_تيرمينال_BAR_PASS": "mcpsentinel.reporting.terminal.BAR_PASS",
    "مكبسينتينيل_ريبورتينج_تيرمينال_BRAND": "mcpsentinel.reporting.terminal.BRAND",
    "مكبسينتينيل_ريبورتينج_تيرمينال_DIM": "mcpsentinel.reporting.terminal.DIM",
    "مكبسينتينيل_ريبورتينج_تيرمينال_ERR": "mcpsentinel.reporting.terminal.ERR",
    "مكبسينتينيل_ريبورتينج_تيرمينال_FAIL": "mcpsentinel.reporting.terminal.FAIL",
    "مكبسينتينيل_ريبورتينج_تيرمينال_MUTED": "mcpsentinel.reporting.terminal.MUTED",
    "مكبسينتينيل_ريبورتينج_تيرمينال_PASS": "mcpsentinel.reporting.terminal.PASS",
    "مكبسينتينيل_ريبورتينج_تيرمينال_TYPE_تشيكينج": "mcpsentinel.reporting.terminal.TYPE_CHECKING",
    "مكبسينتينيل_ريبورتينج_تيرمينال_اكسينت": "mcpsentinel.reporting.terminal.ACCENT",
    "مكبسينتينيل_ريبورتينج_جسون_ريبورتير_TYPE_تشيكينج": "mcpsentinel.reporting.json_reporter.TYPE_CHECKING",
    "مكبسينتينيل_ريبورتينج_جونيت_ريبورتير_TYPE_تشيكينج": "mcpsentinel.reporting.junit_reporter.TYPE_CHECKING",
    "مكبسينتينيل_ريبورتينج_هتمل_ريبورتير_HTML_تيمبلات": "mcpsentinel.reporting.html_reporter.HTML_TEMPLATE",
    "مكبسينتينيل_ريبورتينج_هتمل_ريبورتير_TYPE_تشيكينج": "mcpsentinel.reporting.html_reporter.TYPE_CHECKING",
    "مكبسينتينيل_ريبورتينج_ورتشيستراتور_TYPE_تشيكينج": "mcpsentinel.reporting.orchestrator.TYPE_CHECKING",
    "مكبسينتينيل_كلي_ديسكوفير_كمد_TYPE_تشيكينج": "mcpsentinel.cli.discover_cmd.TYPE_CHECKING",
    "مكبسينتينيل_كلي_شغّل_كمد_TYPE_تشيكينج": "mcpsentinel.cli.run_cmd.TYPE_CHECKING",
    "مكبسينتينيل_كلي_ينيت_كمد_افتراضي_إعداد": "mcpsentinel.cli.init_cmd.DEFAULT_CONFIG",
    "مكبسينتينيل_كلينت_سيسيون_TYPE_تشيكينج": "mcpsentinel.client.session.TYPE_CHECKING",
    "مكبسينتينيل_كلينت_فاكتوري_TYPE_تشيكينج": "mcpsentinel.client.factory.TYPE_CHECKING",
    "مكبسينتينيل_موديلس_ينومس_ترانسبورت_SSE": "mcpsentinel.models.enums.Transport.SSE",
    "مكبسينتينيل_موديلس_ينومس_ترانسبورت_STDIO": "mcpsentinel.models.enums.Transport.STDIO",
    "مكبسينتينيل_موديلس_ينومس_ترانسبورت_ستريمابل_HTTP": "mcpsentinel.models.enums.Transport.STREAMABLE_HTTP",
    "مكبسينتينيل_موديلس_ينومس_تيست_ستاتوس_باسيد": "mcpsentinel.models.enums.TestStatus.PASSED",
    "مكبسينتينيل_موديلس_ينومس_تيست_ستاتوس_سكيبيد": "mcpsentinel.models.enums.TestStatus.SKIPPED",
    "مكبسينتينيل_موديلس_ينومس_تيست_ستاتوس_فيليد": "mcpsentinel.models.enums.TestStatus.FAILED",
    "مكبسينتينيل_موديلس_ينومس_تيست_ستاتوس_يروريد": "mcpsentinel.models.enums.TestStatus.ERRORED",
    "مكبسينتينيل_موديلس_ينومس_تيست_نمط_FUZZ": "mcpsentinel.models.enums.TestMode.FUZZ",
    "مكبسينتينيل_موديلس_ينومس_تيست_نمط_ستشيما": "mcpsentinel.models.enums.TestMode.SCHEMA",
    "مكبسينتينيل_موديلس_ينومس_سيفيريتي_HIGH": "mcpsentinel.models.enums.Severity.HIGH",
    "مكبسينتينيل_موديلس_ينومس_سيفيريتي_LOW": "mcpsentinel.models.enums.Severity.LOW",
    "مكبسينتينيل_موديلس_ينومس_سيفيريتي_كريتيكال": "mcpsentinel.models.enums.Severity.CRITICAL",
    "مكبسينتينيل_موديلس_ينومس_سيفيريتي_ميديوم": "mcpsentinel.models.enums.Severity.MEDIUM",
    "مكبسينتينيل_موديلس_ينومس_فيلور_كاتيجوري_CRASH": "mcpsentinel.models.enums.FailureCategory.CRASH",
    "مكبسينتينيل_موديلس_ينومس_فيلور_كاتيجوري_روبوستنيس_ويكنيس": "mcpsentinel.models.enums.FailureCategory.ROBUSTNESS_WEAKNESS",
    "مكبسينتينيل_موديلس_ينومس_فيلور_كاتيجوري_رونتيم_ERROR": "mcpsentinel.models.enums.FailureCategory.RUNTIME_ERROR",
    "مكبسينتينيل_موديلس_ينومس_فيلور_كاتيجوري_ستشيما_فاليداتيون": "mcpsentinel.models.enums.FailureCategory.SCHEMA_VALIDATION",
    "مكبسينتينيل_موديلس_ينومس_فيلور_كاتيجوري_كونيكتيون_ERROR": "mcpsentinel.models.enums.FailureCategory.CONNECTION_ERROR",
    "مكبسينتينيل_موديلس_ينومس_فيلور_كاتيجوري_مهلة": "mcpsentinel.models.enums.FailureCategory.TIMEOUT",
    "مكبسينتينيل_موديلس_ينومس_فيلور_كاتيجوري_يمبروبير_ERROR_هاندلينج": "mcpsentinel.models.enums.FailureCategory.IMPROPER_ERROR_HANDLING",
    "مكبسينتينيل_موديلس_ينومس_يكسيت_كود_NO_TOOLS": "mcpsentinel.models.enums.ExitCode.NO_TOOLS",
    "مكبسينتينيل_موديلس_ينومس_يكسيت_كود_TESTS_فيليد": "mcpsentinel.models.enums.ExitCode.TESTS_FAILED",
    "مكبسينتينيل_موديلس_ينومس_يكسيت_كود_إعداد_ERROR": "mcpsentinel.models.enums.ExitCode.CONFIG_ERROR",
    "مكبسينتينيل_موديلس_ينومس_يكسيت_كود_سوكسيس": "mcpsentinel.models.enums.ExitCode.SUCCESS",
    "مكبسينتينيل_يفالواتيون_أساس_TYPE_تشيكينج": "mcpsentinel.evaluation.base.TYPE_CHECKING",
    "مكبسينتينيل_يفالواتيون_ستشيما_تشيكير_ريسبونس_TIME_ثريشولد_MS": "mcpsentinel.evaluation.schema_checker.RESPONSE_TIME_THRESHOLD_MS",
    "مكبسينتينيل_يفالواتيون_فوز_تشيكير_ريسبونس_TIME_ثريشولد_MS": "mcpsentinel.evaluation.fuzz_checker.RESPONSE_TIME_THRESHOLD_MS",
    "مكبسينتينيل_يكسيكوتيون_رونير_TYPE_تشيكينج": "mcpsentinel.execution.runner.TYPE_CHECKING",
    "مكبسينتينيل_يكسيكوتيون_يكسيكوتور_TYPE_تشيكينج": "mcpsentinel.execution.executor.TYPE_CHECKING",
}

IMPORT_MODULES = ['mcpsentinel', 'mcpsentinel.cli.app', 'mcpsentinel.cli.discover_cmd', 'mcpsentinel.cli.init_cmd', 'mcpsentinel.cli.run_cmd', 'mcpsentinel.client.factory', 'mcpsentinel.client.session', 'mcpsentinel.config.loader', 'mcpsentinel.config.models', 'mcpsentinel.discovery.analyzer', 'mcpsentinel.discovery.models', 'mcpsentinel.errors', 'mcpsentinel.evaluation.base', 'mcpsentinel.evaluation.fuzz_checker', 'mcpsentinel.evaluation.schema_checker', 'mcpsentinel.execution.executor', 'mcpsentinel.execution.runner', 'mcpsentinel.generation.base', 'mcpsentinel.generation.fuzz_gen', 'mcpsentinel.generation.payloads', 'mcpsentinel.generation.schema_gen', 'mcpsentinel.generation.strategies', 'mcpsentinel.logging.call_logger', 'mcpsentinel.models.enums', 'mcpsentinel.models.report', 'mcpsentinel.models.test_case', 'mcpsentinel.models.test_result', 'mcpsentinel.reporting.base', 'mcpsentinel.reporting.html_reporter', 'mcpsentinel.reporting.json_reporter', 'mcpsentinel.reporting.junit_reporter', 'mcpsentinel.reporting.orchestrator', 'mcpsentinel.reporting.terminal']
IMPORT_CHECK = r"(?<![\w.])(?:mcpsentinel)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MCP_SENTINEL_HELP = [
    "# mcp_sentinel - مكتبة mcpsentinel للغة APL",
]

_MCP_SENTINEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mcp_sentinel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MCP_SENTINEL_CONSTS:
        return MCP_SENTINEL_CONSTS[word]
    if word in MCP_SENTINEL_FUNCS:
        return MCP_SENTINEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MCP_SENTINEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MCP_SENTINEL_TOKEN.sub(_mcp_sentinel_replace, text)
