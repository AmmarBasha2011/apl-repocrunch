# مكتبة repocrunch للغة APL

مكتبة repocrunch للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `repocrunch`.

## التثبيت

```
عمار مكتبة تحميل repocrunch
```

أو من داخل مشروعك:

```apl
استورد repocrunch
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `repocrunch`، فلازم تكون متسطبة:

```
pip install repocrunch
```

## الكلمات اللي بتضيفها

**48 عنصراً عربياً** (الدوال: 44، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريبوكرونتش_ابي_اناليز` | `repocrunch.api.analyze` | دالة |
| `ريبوكرونتش_ابي_هيلث` | `repocrunch.api.health` | دالة |
| `ريبوكرونتش_اناليز` | `repocrunch.analyze` | دالة |
| `ريبوكرونتش_اناليز_تزامن` | `repocrunch.analyze_sync` | دالة |
| `ريبوكرونتش_اناليزير_اناليز_ريبو` | `repocrunch.analyzer.analyze_repo` | دالة |
| `ريبوكرونتش_اناليزير_بارس_ريبو_ينبوت` | `repocrunch.analyzer.parse_repo_input` | دالة |
| `ريبوكرونتش_بارسيرس_باكاج_جسون_بارس_باكاج_جسون` | `repocrunch.parsers.package_json.parse_package_json` | دالة |
| `ريبوكرونتش_بارسيرس_باكاج_جسون_باكاج_جسون_نتيجة` | `repocrunch.parsers.package_json.PackageJsonResult` | دالة |
| `ريبوكرونتش_بارسيرس_بوم_كسمل_بارس_بوم_كسمل` | `repocrunch.parsers.pom_xml.parse_pom_xml` | دالة |
| `ريبوكرونتش_بارسيرس_بوم_كسمل_بوم_كسمل_نتيجة` | `repocrunch.parsers.pom_xml.PomXmlResult` | دالة |
| `ريبوكرونتش_بارسيرس_بويلد_جرادل_بارس_بويلد_جرادل` | `repocrunch.parsers.build_gradle.parse_build_gradle` | دالة |
| `ريبوكرونتش_بارسيرس_بويلد_جرادل_جرادل_نتيجة` | `repocrunch.parsers.build_gradle.GradleResult` | دالة |
| `ريبوكرونتش_بارسيرس_بيبروجيكت_تومل_بارس_بيبروجيكت_تومل` | `repocrunch.parsers.pyproject_toml.parse_pyproject_toml` | دالة |
| `ريبوكرونتش_بارسيرس_بيبروجيكت_تومل_بيبروجيكت_نتيجة` | `repocrunch.parsers.pyproject_toml.PyprojectResult` | دالة |
| `ريبوكرونتش_بارسيرس_جو_مود_بارس_جو_مود` | `repocrunch.parsers.go_mod.parse_go_mod` | دالة |
| `ريبوكرونتش_بارسيرس_جيمفيل_بارس_جيمفيل` | `repocrunch.parsers.gemfile.parse_gemfile` | دالة |
| `ريبوكرونتش_بارسيرس_جيمفيل_جيمفيل_نتيجة` | `repocrunch.parsers.gemfile.GemfileResult` | دالة |
| `ريبوكرونتش_بارسيرس_ريكويريمينتس_تكست_بارس_ريكويريمينتس_تكست` | `repocrunch.parsers.requirements_txt.parse_requirements_txt` | دالة |
| `ريبوكرونتش_بارسيرس_كارجو_تومل_بارس_كارجو_تومل` | `repocrunch.parsers.cargo_toml.parse_cargo_toml` | دالة |
| `ريبوكرونتش_بارسيرس_كارجو_تومل_كارجو_نتيجة` | `repocrunch.parsers.cargo_toml.CargoResult` | دالة |
| `ريبوكرونتش_بارسيرس_كماكيليستس_بارس_كماكيليستس` | `repocrunch.parsers.cmakelists.parse_cmakelists` | دالة |
| `ريبوكرونتش_كلي_اناليز` | `repocrunch.cli.analyze` | دالة |
| `ريبوكرونتش_كلي_سيرف` | `repocrunch.cli.serve` | دالة |
| `ريبوكرونتش_كلي_فيرسيون` | `repocrunch.cli.version` | دالة |
| `ريبوكرونتش_كلي_مكب` | `repocrunch.cli.mcp` | دالة |
| `ريبوكرونتش_كلينت_جيت_هوب_كلينت` | `repocrunch.client.GitHubClient` | دالة |
| `ريبوكرونتش_كلينت_جيت_هوب_كلينت_أغلق` | `repocrunch.client.GitHubClient.close` | دالة |
| `ريبوكرونتش_كلينت_جيت_هوب_كلينت_جلب` | `repocrunch.client.GitHubClient.get` | دالة |
| `ريبوكرونتش_كلينت_جيت_هوب_كلينت_جلب_كونتريبوتور_عدد` | `repocrunch.client.GitHubClient.get_contributor_count` | دالة |
| `ريبوكرونتش_كلينت_جيت_هوب_كلينت_جلب_ملف_كونتينت` | `repocrunch.client.GitHubClient.get_file_content` | دالة |
| `ريبوكرونتش_كلينت_معدل_حد_خطأ` | `repocrunch.client.RateLimitError` | دالة |
| `ريبوكرونتش_موديلس_ارتشيتيكتور` | `repocrunch.models.Architecture` | دالة |
| `ريبوكرونتش_موديلس_تيتش_ستاك` | `repocrunch.models.TechStack` | دالة |
| `ريبوكرونتش_موديلس_ريبو_اناليسيس` | `repocrunch.models.RepoAnalysis` | دالة |
| `ريبوكرونتش_موديلس_ريبو_سوماري` | `repocrunch.models.RepoSummary` | دالة |
| `ريبوكرونتش_موديلس_سيكوريتي` | `repocrunch.models.Security` | دالة |
| `ريبوكرونتش_موديلس_كوميت_فريكوينسي` | `repocrunch.models.CommitFrequency` | دالة |
| `ريبوكرونتش_موديلس_مينتينانك_ستاتوس` | `repocrunch.models.MaintenanceStatus` | دالة |
| `ريبوكرونتش_موديلس_هيلث` | `repocrunch.models.Health` | دالة |
| `ريبوكرونتش_يكستراكتورس_ارتشيتيكتور_يكستراكت_ارتشيتيكتور` | `repocrunch.extractors.architecture.extract_architecture` | دالة |
| `ريبوكرونتش_يكستراكتورس_تيتش_ستاك_يكستراكت_تيتش_ستاك` | `repocrunch.extractors.tech_stack.extract_tech_stack` | دالة |
| `ريبوكرونتش_يكستراكتورس_سيكوريتي_يكستراكت_سيكوريتي` | `repocrunch.extractors.security.extract_security` | دالة |
| `ريبوكرونتش_يكستراكتورس_ميتاداتا_يكستراكت_ميتاداتا` | `repocrunch.extractors.metadata.extract_metadata` | دالة |
| `ريبوكرونتش_يكستراكتورس_هيلث_يكستراكت_هيلث` | `repocrunch.extractors.health.extract_health` | دالة |
| `ريبوكرونتش_ستشيما_فيرسيون` | `repocrunch.SCHEMA_VERSION` | ثابت |
| `ريبوكرونتش_كلينت_CACHE_MAX` | `repocrunch.client.CACHE_MAX` | ثابت |
| `ريبوكرونتش_كلينت_جيثوب_API` | `repocrunch.client.GITHUB_API` | ثابت |
| `ريبوكرونتش_موديلس_ستشيما_فيرسيون` | `repocrunch.models.SCHEMA_VERSION` | ثابت |
