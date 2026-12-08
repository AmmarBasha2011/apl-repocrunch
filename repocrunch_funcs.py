"""مولّد تلقائياً — مكتبة repocrunch لـ APL.

مكتبة repocrunch للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية repocrunch، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REPOCRUNCH_FUNCS = {
    "ريبوكرونتش_ابي_اناليز": "repocrunch.api.analyze",
    "ريبوكرونتش_ابي_هيلث": "repocrunch.api.health",
    "ريبوكرونتش_اناليز": "repocrunch.analyze",
    "ريبوكرونتش_اناليز_تزامن": "repocrunch.analyze_sync",
    "ريبوكرونتش_اناليزير_اناليز_ريبو": "repocrunch.analyzer.analyze_repo",
    "ريبوكرونتش_اناليزير_بارس_ريبو_ينبوت": "repocrunch.analyzer.parse_repo_input",
    "ريبوكرونتش_بارسيرس_باكاج_جسون_بارس_باكاج_جسون": "repocrunch.parsers.package_json.parse_package_json",
    "ريبوكرونتش_بارسيرس_باكاج_جسون_باكاج_جسون_نتيجة": "repocrunch.parsers.package_json.PackageJsonResult",
    "ريبوكرونتش_بارسيرس_بوم_كسمل_بارس_بوم_كسمل": "repocrunch.parsers.pom_xml.parse_pom_xml",
    "ريبوكرونتش_بارسيرس_بوم_كسمل_بوم_كسمل_نتيجة": "repocrunch.parsers.pom_xml.PomXmlResult",
    "ريبوكرونتش_بارسيرس_بويلد_جرادل_بارس_بويلد_جرادل": "repocrunch.parsers.build_gradle.parse_build_gradle",
    "ريبوكرونتش_بارسيرس_بويلد_جرادل_جرادل_نتيجة": "repocrunch.parsers.build_gradle.GradleResult",
    "ريبوكرونتش_بارسيرس_بيبروجيكت_تومل_بارس_بيبروجيكت_تومل": "repocrunch.parsers.pyproject_toml.parse_pyproject_toml",
    "ريبوكرونتش_بارسيرس_بيبروجيكت_تومل_بيبروجيكت_نتيجة": "repocrunch.parsers.pyproject_toml.PyprojectResult",
    "ريبوكرونتش_بارسيرس_جو_مود_بارس_جو_مود": "repocrunch.parsers.go_mod.parse_go_mod",
    "ريبوكرونتش_بارسيرس_جيمفيل_بارس_جيمفيل": "repocrunch.parsers.gemfile.parse_gemfile",
    "ريبوكرونتش_بارسيرس_جيمفيل_جيمفيل_نتيجة": "repocrunch.parsers.gemfile.GemfileResult",
    "ريبوكرونتش_بارسيرس_ريكويريمينتس_تكست_بارس_ريكويريمينتس_تكست": "repocrunch.parsers.requirements_txt.parse_requirements_txt",
    "ريبوكرونتش_بارسيرس_كارجو_تومل_بارس_كارجو_تومل": "repocrunch.parsers.cargo_toml.parse_cargo_toml",
    "ريبوكرونتش_بارسيرس_كارجو_تومل_كارجو_نتيجة": "repocrunch.parsers.cargo_toml.CargoResult",
    "ريبوكرونتش_بارسيرس_كماكيليستس_بارس_كماكيليستس": "repocrunch.parsers.cmakelists.parse_cmakelists",
    "ريبوكرونتش_كلي_اناليز": "repocrunch.cli.analyze",
    "ريبوكرونتش_كلي_سيرف": "repocrunch.cli.serve",
    "ريبوكرونتش_كلي_فيرسيون": "repocrunch.cli.version",
    "ريبوكرونتش_كلي_مكب": "repocrunch.cli.mcp",
    "ريبوكرونتش_كلينت_جيت_هوب_كلينت": "repocrunch.client.GitHubClient",
    "ريبوكرونتش_كلينت_جيت_هوب_كلينت_أغلق": "repocrunch.client.GitHubClient.close",
    "ريبوكرونتش_كلينت_جيت_هوب_كلينت_جلب": "repocrunch.client.GitHubClient.get",
    "ريبوكرونتش_كلينت_جيت_هوب_كلينت_جلب_كونتريبوتور_عدد": "repocrunch.client.GitHubClient.get_contributor_count",
    "ريبوكرونتش_كلينت_جيت_هوب_كلينت_جلب_ملف_كونتينت": "repocrunch.client.GitHubClient.get_file_content",
    "ريبوكرونتش_كلينت_معدل_حد_خطأ": "repocrunch.client.RateLimitError",
    "ريبوكرونتش_موديلس_ارتشيتيكتور": "repocrunch.models.Architecture",
    "ريبوكرونتش_موديلس_تيتش_ستاك": "repocrunch.models.TechStack",
    "ريبوكرونتش_موديلس_ريبو_اناليسيس": "repocrunch.models.RepoAnalysis",
    "ريبوكرونتش_موديلس_ريبو_سوماري": "repocrunch.models.RepoSummary",
    "ريبوكرونتش_موديلس_سيكوريتي": "repocrunch.models.Security",
    "ريبوكرونتش_موديلس_كوميت_فريكوينسي": "repocrunch.models.CommitFrequency",
    "ريبوكرونتش_موديلس_مينتينانك_ستاتوس": "repocrunch.models.MaintenanceStatus",
    "ريبوكرونتش_موديلس_هيلث": "repocrunch.models.Health",
    "ريبوكرونتش_يكستراكتورس_ارتشيتيكتور_يكستراكت_ارتشيتيكتور": "repocrunch.extractors.architecture.extract_architecture",
    "ريبوكرونتش_يكستراكتورس_تيتش_ستاك_يكستراكت_تيتش_ستاك": "repocrunch.extractors.tech_stack.extract_tech_stack",
    "ريبوكرونتش_يكستراكتورس_سيكوريتي_يكستراكت_سيكوريتي": "repocrunch.extractors.security.extract_security",
    "ريبوكرونتش_يكستراكتورس_ميتاداتا_يكستراكت_ميتاداتا": "repocrunch.extractors.metadata.extract_metadata",
    "ريبوكرونتش_يكستراكتورس_هيلث_يكستراكت_هيلث": "repocrunch.extractors.health.extract_health",
}

REPOCRUNCH_CONSTS = {
    "ريبوكرونتش_ستشيما_فيرسيون": "repocrunch.SCHEMA_VERSION",
    "ريبوكرونتش_كلينت_CACHE_MAX": "repocrunch.client.CACHE_MAX",
    "ريبوكرونتش_كلينت_جيثوب_API": "repocrunch.client.GITHUB_API",
    "ريبوكرونتش_موديلس_ستشيما_فيرسيون": "repocrunch.models.SCHEMA_VERSION",
}

IMPORT_MODULES = ['repocrunch', 'repocrunch.analyzer', 'repocrunch.api', 'repocrunch.cli', 'repocrunch.client', 'repocrunch.extractors.architecture', 'repocrunch.extractors.health', 'repocrunch.extractors.metadata', 'repocrunch.extractors.security', 'repocrunch.extractors.tech_stack', 'repocrunch.models', 'repocrunch.parsers.build_gradle', 'repocrunch.parsers.cargo_toml', 'repocrunch.parsers.cmakelists', 'repocrunch.parsers.gemfile', 'repocrunch.parsers.go_mod', 'repocrunch.parsers.package_json', 'repocrunch.parsers.pom_xml', 'repocrunch.parsers.pyproject_toml', 'repocrunch.parsers.requirements_txt']
IMPORT_CHECK = r"(?<![\w.])(?:repocrunch)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REPOCRUNCH_HELP = [
    "# repocrunch - مكتبة repocrunch للغة APL",
]

_REPOCRUNCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _repocrunch_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REPOCRUNCH_CONSTS:
        return REPOCRUNCH_CONSTS[word]
    if word in REPOCRUNCH_FUNCS:
        return REPOCRUNCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REPOCRUNCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REPOCRUNCH_TOKEN.sub(_repocrunch_replace, text)
