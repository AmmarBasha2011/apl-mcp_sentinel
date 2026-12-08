# مكتبة mcp_sentinel للغة APL

مكتبة mcpsentinel للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mcpsentinel`.

## التثبيت

```
عمار مكتبة تحميل mcp_sentinel
```

أو من داخل مشروعك:

```apl
استورد mcpsentinel
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mcpsentinel`، فلازم تكون متسطبة:

```
pip install mcp-sentinel
```

## الكلمات اللي بتضيفها

**144 عنصراً عربياً** (الدوال: 85، الثوابت: 59).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكبسينتينيل_إعداد_لودير_حمّل_إعداد` | `mcpsentinel.config.loader.load_config` | دالة |
| `مكبسينتينيل_إعداد_موديلس_MCP_سينتينيل_إعداد` | `mcpsentinel.config.models.MCPSentinelConfig` | دالة |
| `مكبسينتينيل_إعداد_موديلس_ريبورتينج_إعداد` | `mcpsentinel.config.models.ReportingConfig` | دالة |
| `مكبسينتينيل_إعداد_موديلس_ريبورتينج_إعداد_فاليدات_فورماتس` | `mcpsentinel.config.models.ReportingConfig.validate_formats` | دالة |
| `مكبسينتينيل_إعداد_موديلس_ستشيما_نمط_إعداد` | `mcpsentinel.config.models.SchemaModeConfig` | دالة |
| `مكبسينتينيل_إعداد_موديلس_سيرفير_إعداد` | `mcpsentinel.config.models.ServerConfig` | دالة |
| `مكبسينتينيل_إعداد_موديلس_فوز_نمط_إعداد` | `mcpsentinel.config.models.FuzzModeConfig` | دالة |
| `مكبسينتينيل_إعداد_موديلس_يكسيكوتيون_إعداد` | `mcpsentinel.config.models.ExecutionConfig` | دالة |
| `مكبسينتينيل_إعداد_موديلس_يكسيكوتيون_إعداد_فاليدات_كونكورينسي` | `mcpsentinel.config.models.ExecutionConfig.validate_concurrency` | دالة |
| `مكبسينتينيل_إعداد_موديلس_يكسيكوتيون_إعداد_فاليدات_معدل_حد` | `mcpsentinel.config.models.ExecutionConfig.validate_rate_limit` | دالة |
| `مكبسينتينيل_تسجيل_استدعاء_لوجير_استدعاء_لوجير` | `mcpsentinel.logging.call_logger.CallLogger` | دالة |
| `مكبسينتينيل_تسجيل_استدعاء_لوجير_استدعاء_لوجير_ريكورد` | `mcpsentinel.logging.call_logger.CallLogger.record` | دالة |
| `مكبسينتينيل_جينيراتيون_أساس_أساس_جينيراتور` | `mcpsentinel.generation.base.BaseGenerator` | دالة |
| `مكبسينتينيل_جينيراتيون_أساس_أساس_جينيراتور_جينيرات` | `mcpsentinel.generation.base.BaseGenerator.generate` | دالة |
| `مكبسينتينيل_جينيراتيون_بيلودس_ينجيكتيون_بيلود` | `mcpsentinel.generation.payloads.InjectionPayload` | دالة |
| `مكبسينتينيل_جينيراتيون_ستراتيجيس_باونداري_قيمة` | `mcpsentinel.generation.strategies.BoundaryValue` | دالة |
| `مكبسينتينيل_جينيراتيون_ستراتيجيس_قيمة_جينيراتور` | `mcpsentinel.generation.strategies.ValueGenerator` | دالة |
| `مكبسينتينيل_جينيراتيون_ستراتيجيس_قيمة_جينيراتور_باونداري_فيولاتيونس` | `mcpsentinel.generation.strategies.ValueGenerator.boundary_violations` | دالة |
| `مكبسينتينيل_جينيراتيون_ستراتيجيس_قيمة_جينيراتور_سيمانتيك_فوز_بيلودس` | `mcpsentinel.generation.strategies.ValueGenerator.semantic_fuzz_payloads` | دالة |
| `مكبسينتينيل_جينيراتيون_ستراتيجيس_قيمة_جينيراتور_فاليد_باونداريس` | `mcpsentinel.generation.strategies.ValueGenerator.valid_boundaries` | دالة |
| `مكبسينتينيل_جينيراتيون_ستراتيجيس_قيمة_جينيراتور_فاليد_قيم_فول` | `mcpsentinel.generation.strategies.ValueGenerator.valid_values_full` | دالة |
| `مكبسينتينيل_جينيراتيون_ستراتيجيس_قيمة_جينيراتور_فاليد_قيمة` | `mcpsentinel.generation.strategies.ValueGenerator.valid_value` | دالة |
| `مكبسينتينيل_جينيراتيون_ستراتيجيس_قيمة_جينيراتور_ورونج_أنواع` | `mcpsentinel.generation.strategies.ValueGenerator.wrong_types` | دالة |
| `مكبسينتينيل_جينيراتيون_ستراتيجيس_قيمة_جينيراتور_يمبتي_قيم` | `mcpsentinel.generation.strategies.ValueGenerator.empty_values` | دالة |
| `مكبسينتينيل_جينيراتيون_ستراتيجيس_يمبتي_قيمة` | `mcpsentinel.generation.strategies.EmptyValue` | دالة |
| `مكبسينتينيل_جينيراتيون_ستشيما_جين_ستشيما_تيست_جينيراتور` | `mcpsentinel.generation.schema_gen.SchemaTestGenerator` | دالة |
| `مكبسينتينيل_جينيراتيون_ستشيما_جين_ستشيما_تيست_جينيراتور_جينيرات` | `mcpsentinel.generation.schema_gen.SchemaTestGenerator.generate` | دالة |
| `مكبسينتينيل_جينيراتيون_فوز_جين_فوز_تيست_جينيراتور` | `mcpsentinel.generation.fuzz_gen.FuzzTestGenerator` | دالة |
| `مكبسينتينيل_جينيراتيون_فوز_جين_فوز_تيست_جينيراتور_جينيرات` | `mcpsentinel.generation.fuzz_gen.FuzzTestGenerator.generate` | دالة |
| `مكبسينتينيل_ديسكوفيري_اناليزير_تول_اناليزير` | `mcpsentinel.discovery.analyzer.ToolAnalyzer` | دالة |
| `مكبسينتينيل_ديسكوفيري_اناليزير_تول_اناليزير_اناليز` | `mcpsentinel.discovery.analyzer.ToolAnalyzer.analyze` | دالة |
| `مكبسينتينيل_ديسكوفيري_موديلس_بارام_معلومات` | `mcpsentinel.discovery.models.ParamInfo` | دالة |
| `مكبسينتينيل_ديسكوفيري_موديلس_تول_معلومات` | `mcpsentinel.discovery.models.ToolInfo` | دالة |
| `مكبسينتينيل_ريبورتينج_أساس_أساس_ريبورتير` | `mcpsentinel.reporting.base.BaseReporter` | دالة |
| `مكبسينتينيل_ريبورتينج_أساس_أساس_ريبورتير_ريندير` | `mcpsentinel.reporting.base.BaseReporter.render` | دالة |
| `مكبسينتينيل_ريبورتينج_تيرمينال_تيرمينال_ريبورتير` | `mcpsentinel.reporting.terminal.TerminalReporter` | دالة |
| `مكبسينتينيل_ريبورتينج_تيرمينال_تيرمينال_ريبورتير_ريندير` | `mcpsentinel.reporting.terminal.TerminalReporter.render` | دالة |
| `مكبسينتينيل_ريبورتينج_جسون_ريبورتير_جسون_ريبورتير` | `mcpsentinel.reporting.json_reporter.JsonReporter` | دالة |
| `مكبسينتينيل_ريبورتينج_جسون_ريبورتير_جسون_ريبورتير_ريندير` | `mcpsentinel.reporting.json_reporter.JsonReporter.render` | دالة |
| `مكبسينتينيل_ريبورتينج_جونيت_ريبورتير_جونيت_ريبورتير` | `mcpsentinel.reporting.junit_reporter.JunitReporter` | دالة |
| `مكبسينتينيل_ريبورتينج_جونيت_ريبورتير_جونيت_ريبورتير_ريندير` | `mcpsentinel.reporting.junit_reporter.JunitReporter.render` | دالة |
| `مكبسينتينيل_ريبورتينج_هتمل_ريبورتير_هتمل_ريبورتير` | `mcpsentinel.reporting.html_reporter.HtmlReporter` | دالة |
| `مكبسينتينيل_ريبورتينج_هتمل_ريبورتير_هتمل_ريبورتير_ريندير` | `mcpsentinel.reporting.html_reporter.HtmlReporter.render` | دالة |
| `مكبسينتينيل_ريبورتينج_ورتشيستراتور_ريندير_ريبورتس` | `mcpsentinel.reporting.orchestrator.render_reports` | دالة |
| `مكبسينتينيل_كلي_اب_كلي` | `mcpsentinel.cli.app.cli` | دالة |
| `مكبسينتينيل_كلي_اب_مين` | `mcpsentinel.cli.app.main` | دالة |
| `مكبسينتينيل_كلي_ديسكوفير_كمد_ديسكوفير` | `mcpsentinel.cli.discover_cmd.discover` | دالة |
| `مكبسينتينيل_كلي_شغّل_كمد_شغّل` | `mcpsentinel.cli.run_cmd.run` | دالة |
| `مكبسينتينيل_كلي_ينيت_كمد_ينيت` | `mcpsentinel.cli.init_cmd.init` | دالة |
| `مكبسينتينيل_كلينت_سيسيون_MCP_سيسيون_كونتيكست` | `mcpsentinel.client.session.MCPSessionContext` | دالة |
| `مكبسينتينيل_كلينت_سيسيون_افتح_مكب_سيسيون` | `mcpsentinel.client.session.open_mcp_session` | دالة |
| `مكبسينتينيل_كلينت_فاكتوري_إنشاء_ترانسبورت` | `mcpsentinel.client.factory.create_transport` | دالة |
| `مكبسينتينيل_موديلس_تيست_كاس_تيست_كاس` | `mcpsentinel.models.test_case.TestCase` | دالة |
| `مكبسينتينيل_موديلس_تيست_كاس_تيست_كاس_فاليدات_يكسبيكتيد_بيهافيور` | `mcpsentinel.models.test_case.TestCase.validate_expected_behavior` | دالة |
| `مكبسينتينيل_موديلس_تيست_نتيجة_تشيك_نتيجة` | `mcpsentinel.models.test_result.CheckResult` | دالة |
| `مكبسينتينيل_موديلس_تيست_نتيجة_تول_استدعاء_سجل` | `mcpsentinel.models.test_result.ToolCallLog` | دالة |
| `مكبسينتينيل_موديلس_تيست_نتيجة_تيست_نتيجة` | `mcpsentinel.models.test_result.TestResult` | دالة |
| `مكبسينتينيل_موديلس_ريبورت_تول_ريبورت` | `mcpsentinel.models.report.ToolReport` | دالة |
| `مكبسينتينيل_موديلس_ريبورت_تيست_ريبورت` | `mcpsentinel.models.report.TestReport` | دالة |
| `مكبسينتينيل_موديلس_ريبورت_سوماري` | `mcpsentinel.models.report.Summary` | دالة |
| `مكبسينتينيل_موديلس_ريبورت_نمط_سوماري` | `mcpsentinel.models.report.ModeSummary` | دالة |
| `مكبسينتينيل_موديلس_ينومس_ترانسبورت` | `mcpsentinel.models.enums.Transport` | دالة |
| `مكبسينتينيل_موديلس_ينومس_تيست_ستاتوس` | `mcpsentinel.models.enums.TestStatus` | دالة |
| `مكبسينتينيل_موديلس_ينومس_تيست_نمط` | `mcpsentinel.models.enums.TestMode` | دالة |
| `مكبسينتينيل_موديلس_ينومس_سيفيريتي` | `mcpsentinel.models.enums.Severity` | دالة |
| `مكبسينتينيل_موديلس_ينومس_فيلور_كاتيجوري` | `mcpsentinel.models.enums.FailureCategory` | دالة |
| `مكبسينتينيل_موديلس_ينومس_يكسيت_كود` | `mcpsentinel.models.enums.ExitCode` | دالة |
| `مكبسينتينيل_يرورس_MCP_سينتينيل_خطأ` | `mcpsentinel.errors.MCPSentinelError` | دالة |
| `مكبسينتينيل_يرورس_MCP_كونيكتيون_خطأ` | `mcpsentinel.errors.MCPConnectionError` | دالة |
| `مكبسينتينيل_يرورس_إعداد_خطأ` | `mcpsentinel.errors.ConfigError` | دالة |
| `مكبسينتينيل_يرورس_ستشيما_بارس_خطأ` | `mcpsentinel.errors.SchemaParseError` | دالة |
| `مكبسينتينيل_يرورس_سيرفير_ستارتوب_خطأ` | `mcpsentinel.errors.ServerStartupError` | دالة |
| `مكبسينتينيل_يرورس_سيرفير_كراش_خطأ` | `mcpsentinel.errors.ServerCrashError` | دالة |
| `مكبسينتينيل_يرورس_نو_تولس_فاوند_خطأ` | `mcpsentinel.errors.NoToolsFoundError` | دالة |
| `مكبسينتينيل_يرورس_ينيتياليزاتيون_خطأ` | `mcpsentinel.errors.InitializationError` | دالة |
| `مكبسينتينيل_يفالواتيون_أساس_أساس_تشيكير` | `mcpsentinel.evaluation.base.BaseChecker` | دالة |
| `مكبسينتينيل_يفالواتيون_أساس_أساس_تشيكير_تشيك` | `mcpsentinel.evaluation.base.BaseChecker.check` | دالة |
| `مكبسينتينيل_يفالواتيون_ستشيما_تشيكير_ستشيما_تشيكير` | `mcpsentinel.evaluation.schema_checker.SchemaChecker` | دالة |
| `مكبسينتينيل_يفالواتيون_ستشيما_تشيكير_ستشيما_تشيكير_تشيك` | `mcpsentinel.evaluation.schema_checker.SchemaChecker.check` | دالة |
| `مكبسينتينيل_يفالواتيون_فوز_تشيكير_فوز_تشيكير` | `mcpsentinel.evaluation.fuzz_checker.FuzzChecker` | دالة |
| `مكبسينتينيل_يفالواتيون_فوز_تشيكير_فوز_تشيكير_تشيك` | `mcpsentinel.evaluation.fuzz_checker.FuzzChecker.check` | دالة |
| `مكبسينتينيل_يكسيكوتيون_رونير_تيست_رونير` | `mcpsentinel.execution.runner.TestRunner` | دالة |
| `مكبسينتينيل_يكسيكوتيون_رونير_تيست_رونير_شغّل` | `mcpsentinel.execution.runner.TestRunner.run` | دالة |
| `مكبسينتينيل_يكسيكوتيون_يكسيكوتور_تيست_يكسيكوتور` | `mcpsentinel.execution.executor.TestExecutor` | دالة |
| `مكبسينتينيل_يكسيكوتيون_يكسيكوتور_تيست_يكسيكوتور_يكسيكوت` | `mcpsentinel.execution.executor.TestExecutor.execute` | دالة |
| `مكبسينتينيل_تسجيل_استدعاء_لوجير_MAX_ديسبلي_طول` | `mcpsentinel.logging.call_logger.MAX_DISPLAY_LENGTH` | ثابت |
| `مكبسينتينيل_تسجيل_استدعاء_لوجير_TYPE_تشيكينج` | `mcpsentinel.logging.call_logger.TYPE_CHECKING` | ثابت |
| `مكبسينتينيل_جينيراتيون_أساس_TYPE_تشيكينج` | `mcpsentinel.generation.base.TYPE_CHECKING` | ثابت |
| `مكبسينتينيل_جينيراتيون_ستراتيجيس_TYPE_تشيكينج` | `mcpsentinel.generation.strategies.TYPE_CHECKING` | ثابت |
| `مكبسينتينيل_جينيراتيون_ستشيما_جين_TYPE_تشيكينج` | `mcpsentinel.generation.schema_gen.TYPE_CHECKING` | ثابت |
| `مكبسينتينيل_جينيراتيون_فوز_جين_TYPE_تشيكينج` | `mcpsentinel.generation.fuzz_gen.TYPE_CHECKING` | ثابت |
| `مكبسينتينيل_ديسكوفيري_اناليزير_TYPE_تشيكينج` | `mcpsentinel.discovery.analyzer.TYPE_CHECKING` | ثابت |
| `مكبسينتينيل_ريبورتينج_أساس_TYPE_تشيكينج` | `mcpsentinel.reporting.base.TYPE_CHECKING` | ثابت |
| `مكبسينتينيل_ريبورتينج_تيرمينال_BAR_BG` | `mcpsentinel.reporting.terminal.BAR_BG` | ثابت |
| `مكبسينتينيل_ريبورتينج_تيرمينال_BAR_ERR` | `mcpsentinel.reporting.terminal.BAR_ERR` | ثابت |
| `مكبسينتينيل_ريبورتينج_تيرمينال_BAR_FAIL` | `mcpsentinel.reporting.terminal.BAR_FAIL` | ثابت |
| `مكبسينتينيل_ريبورتينج_تيرمينال_BAR_PASS` | `mcpsentinel.reporting.terminal.BAR_PASS` | ثابت |
| `مكبسينتينيل_ريبورتينج_تيرمينال_BRAND` | `mcpsentinel.reporting.terminal.BRAND` | ثابت |
| `مكبسينتينيل_ريبورتينج_تيرمينال_DIM` | `mcpsentinel.reporting.terminal.DIM` | ثابت |
| `مكبسينتينيل_ريبورتينج_تيرمينال_ERR` | `mcpsentinel.reporting.terminal.ERR` | ثابت |
| `مكبسينتينيل_ريبورتينج_تيرمينال_FAIL` | `mcpsentinel.reporting.terminal.FAIL` | ثابت |
| `مكبسينتينيل_ريبورتينج_تيرمينال_MUTED` | `mcpsentinel.reporting.terminal.MUTED` | ثابت |
| `مكبسينتينيل_ريبورتينج_تيرمينال_PASS` | `mcpsentinel.reporting.terminal.PASS` | ثابت |
| `مكبسينتينيل_ريبورتينج_تيرمينال_TYPE_تشيكينج` | `mcpsentinel.reporting.terminal.TYPE_CHECKING` | ثابت |
| `مكبسينتينيل_ريبورتينج_تيرمينال_اكسينت` | `mcpsentinel.reporting.terminal.ACCENT` | ثابت |
| `مكبسينتينيل_ريبورتينج_جسون_ريبورتير_TYPE_تشيكينج` | `mcpsentinel.reporting.json_reporter.TYPE_CHECKING` | ثابت |
| `مكبسينتينيل_ريبورتينج_جونيت_ريبورتير_TYPE_تشيكينج` | `mcpsentinel.reporting.junit_reporter.TYPE_CHECKING` | ثابت |
| `مكبسينتينيل_ريبورتينج_هتمل_ريبورتير_HTML_تيمبلات` | `mcpsentinel.reporting.html_reporter.HTML_TEMPLATE` | ثابت |
| `مكبسينتينيل_ريبورتينج_هتمل_ريبورتير_TYPE_تشيكينج` | `mcpsentinel.reporting.html_reporter.TYPE_CHECKING` | ثابت |
| `مكبسينتينيل_ريبورتينج_ورتشيستراتور_TYPE_تشيكينج` | `mcpsentinel.reporting.orchestrator.TYPE_CHECKING` | ثابت |
| `مكبسينتينيل_كلي_ديسكوفير_كمد_TYPE_تشيكينج` | `mcpsentinel.cli.discover_cmd.TYPE_CHECKING` | ثابت |
| `مكبسينتينيل_كلي_شغّل_كمد_TYPE_تشيكينج` | `mcpsentinel.cli.run_cmd.TYPE_CHECKING` | ثابت |
| `مكبسينتينيل_كلي_ينيت_كمد_افتراضي_إعداد` | `mcpsentinel.cli.init_cmd.DEFAULT_CONFIG` | ثابت |
| `مكبسينتينيل_كلينت_سيسيون_TYPE_تشيكينج` | `mcpsentinel.client.session.TYPE_CHECKING` | ثابت |
| `مكبسينتينيل_كلينت_فاكتوري_TYPE_تشيكينج` | `mcpsentinel.client.factory.TYPE_CHECKING` | ثابت |
| `مكبسينتينيل_موديلس_ينومس_ترانسبورت_SSE` | `mcpsentinel.models.enums.Transport.SSE` | ثابت |
| `مكبسينتينيل_موديلس_ينومس_ترانسبورت_STDIO` | `mcpsentinel.models.enums.Transport.STDIO` | ثابت |
| `مكبسينتينيل_موديلس_ينومس_ترانسبورت_ستريمابل_HTTP` | `mcpsentinel.models.enums.Transport.STREAMABLE_HTTP` | ثابت |
| `مكبسينتينيل_موديلس_ينومس_تيست_ستاتوس_باسيد` | `mcpsentinel.models.enums.TestStatus.PASSED` | ثابت |
| `مكبسينتينيل_موديلس_ينومس_تيست_ستاتوس_سكيبيد` | `mcpsentinel.models.enums.TestStatus.SKIPPED` | ثابت |
| `مكبسينتينيل_موديلس_ينومس_تيست_ستاتوس_فيليد` | `mcpsentinel.models.enums.TestStatus.FAILED` | ثابت |
| `مكبسينتينيل_موديلس_ينومس_تيست_ستاتوس_يروريد` | `mcpsentinel.models.enums.TestStatus.ERRORED` | ثابت |
| `مكبسينتينيل_موديلس_ينومس_تيست_نمط_FUZZ` | `mcpsentinel.models.enums.TestMode.FUZZ` | ثابت |
| `مكبسينتينيل_موديلس_ينومس_تيست_نمط_ستشيما` | `mcpsentinel.models.enums.TestMode.SCHEMA` | ثابت |
| `مكبسينتينيل_موديلس_ينومس_سيفيريتي_HIGH` | `mcpsentinel.models.enums.Severity.HIGH` | ثابت |
| `مكبسينتينيل_موديلس_ينومس_سيفيريتي_LOW` | `mcpsentinel.models.enums.Severity.LOW` | ثابت |
| `مكبسينتينيل_موديلس_ينومس_سيفيريتي_كريتيكال` | `mcpsentinel.models.enums.Severity.CRITICAL` | ثابت |
| `مكبسينتينيل_موديلس_ينومس_سيفيريتي_ميديوم` | `mcpsentinel.models.enums.Severity.MEDIUM` | ثابت |
| `مكبسينتينيل_موديلس_ينومس_فيلور_كاتيجوري_CRASH` | `mcpsentinel.models.enums.FailureCategory.CRASH` | ثابت |
| `مكبسينتينيل_موديلس_ينومس_فيلور_كاتيجوري_روبوستنيس_ويكنيس` | `mcpsentinel.models.enums.FailureCategory.ROBUSTNESS_WEAKNESS` | ثابت |
| `مكبسينتينيل_موديلس_ينومس_فيلور_كاتيجوري_رونتيم_ERROR` | `mcpsentinel.models.enums.FailureCategory.RUNTIME_ERROR` | ثابت |
| `مكبسينتينيل_موديلس_ينومس_فيلور_كاتيجوري_ستشيما_فاليداتيون` | `mcpsentinel.models.enums.FailureCategory.SCHEMA_VALIDATION` | ثابت |
| `مكبسينتينيل_موديلس_ينومس_فيلور_كاتيجوري_كونيكتيون_ERROR` | `mcpsentinel.models.enums.FailureCategory.CONNECTION_ERROR` | ثابت |
| `مكبسينتينيل_موديلس_ينومس_فيلور_كاتيجوري_مهلة` | `mcpsentinel.models.enums.FailureCategory.TIMEOUT` | ثابت |
| `مكبسينتينيل_موديلس_ينومس_فيلور_كاتيجوري_يمبروبير_ERROR_هاندلينج` | `mcpsentinel.models.enums.FailureCategory.IMPROPER_ERROR_HANDLING` | ثابت |
| `مكبسينتينيل_موديلس_ينومس_يكسيت_كود_NO_TOOLS` | `mcpsentinel.models.enums.ExitCode.NO_TOOLS` | ثابت |
| `مكبسينتينيل_موديلس_ينومس_يكسيت_كود_TESTS_فيليد` | `mcpsentinel.models.enums.ExitCode.TESTS_FAILED` | ثابت |
| `مكبسينتينيل_موديلس_ينومس_يكسيت_كود_إعداد_ERROR` | `mcpsentinel.models.enums.ExitCode.CONFIG_ERROR` | ثابت |
| `مكبسينتينيل_موديلس_ينومس_يكسيت_كود_سوكسيس` | `mcpsentinel.models.enums.ExitCode.SUCCESS` | ثابت |
| `مكبسينتينيل_يفالواتيون_أساس_TYPE_تشيكينج` | `mcpsentinel.evaluation.base.TYPE_CHECKING` | ثابت |
| `مكبسينتينيل_يفالواتيون_ستشيما_تشيكير_ريسبونس_TIME_ثريشولد_MS` | `mcpsentinel.evaluation.schema_checker.RESPONSE_TIME_THRESHOLD_MS` | ثابت |
| `مكبسينتينيل_يفالواتيون_فوز_تشيكير_ريسبونس_TIME_ثريشولد_MS` | `mcpsentinel.evaluation.fuzz_checker.RESPONSE_TIME_THRESHOLD_MS` | ثابت |
| `مكبسينتينيل_يكسيكوتيون_رونير_TYPE_تشيكينج` | `mcpsentinel.execution.runner.TYPE_CHECKING` | ثابت |
| `مكبسينتينيل_يكسيكوتيون_يكسيكوتور_TYPE_تشيكينج` | `mcpsentinel.execution.executor.TYPE_CHECKING` | ثابت |
