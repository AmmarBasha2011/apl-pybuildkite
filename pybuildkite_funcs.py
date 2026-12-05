"""مولّد تلقائياً — مكتبة pybuildkite لـ APL.

مكتبة pybuildkite للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pybuildkite، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYBUILDKITE_FUNCS = {
    "بيبويلدكيت_اجينتس_اجينتس": "pybuildkite.agents.Agents",
    "بيبويلدكيت_اجينتس_اجينتس_إيقاف_اجينت": "pybuildkite.agents.Agents.stop_agent",
    "بيبويلدكيت_اجينتس_اجينتس_جلب_اجينت": "pybuildkite.agents.Agents.get_agent",
    "بيبويلدكيت_اجينتس_اجينتس_قائمة_كل": "pybuildkite.agents.Agents.list_all",
    "بيبويلدكيت_ارتيفاكتس_ارتيفاكتس": "pybuildkite.artifacts.Artifacts",
    "بيبويلدكيت_ارتيفاكتس_ارتيفاكتس_جلب_ارتيفاكت": "pybuildkite.artifacts.Artifacts.get_artifact",
    "بيبويلدكيت_ارتيفاكتس_ارتيفاكتس_دونلود_ارتيفاكت": "pybuildkite.artifacts.Artifacts.download_artifact",
    "بيبويلدكيت_ارتيفاكتس_ارتيفاكتس_قائمة_ارتيفاكتس_فور_بويلد": "pybuildkite.artifacts.Artifacts.list_artifacts_for_build",
    "بيبويلدكيت_ارتيفاكتس_ارتيفاكتس_قائمة_ارتيفاكتس_فور_جوب": "pybuildkite.artifacts.Artifacts.list_artifacts_for_job",
    "بيبويلدكيت_اكسيس_توكينس_اكسيس_توكينس": "pybuildkite.access_tokens.AccessTokens",
    "بيبويلدكيت_اكسيس_توكينس_اكسيس_توكينس_جلب_توكين": "pybuildkite.access_tokens.AccessTokens.get_token",
    "بيبويلدكيت_اكسيس_توكينس_اكسيس_توكينس_ريفوك_توكين": "pybuildkite.access_tokens.AccessTokens.revoke_token",
    "بيبويلدكيت_انوتاتيونس_انوتاتيونس": "pybuildkite.annotations.Annotations",
    "بيبويلدكيت_انوتاتيونس_انوتاتيونس_قائمة_انوتاتيونس": "pybuildkite.annotations.Annotations.list_annotations",
    "بيبويلدكيت_بويلدس_بويلد_حالة": "pybuildkite.builds.BuildState",
    "بيبويلدكيت_بويلدس_بويلد_كويري_بارامس": "pybuildkite.builds.BuildQueryParams",
    "بيبويلدكيت_بويلدس_بويلدس": "pybuildkite.builds.Builds",
    "بيبويلدكيت_بويلدس_بويلدس_إنشاء_بويلد": "pybuildkite.builds.Builds.create_build",
    "بيبويلدكيت_بويلدس_بويلدس_جلب_بويلد_حسب_رقم": "pybuildkite.builds.Builds.get_build_by_number",
    "بيبويلدكيت_بويلدس_بويلدس_ريبويلد_بويلد": "pybuildkite.builds.Builds.rebuild_build",
    "بيبويلدكيت_بويلدس_بويلدس_قائمة_كل": "pybuildkite.builds.Builds.list_all",
    "بيبويلدكيت_بويلدس_بويلدس_قائمة_كل_فور_بيبيلين": "pybuildkite.builds.Builds.list_all_for_pipeline",
    "بيبويلدكيت_بويلدس_بويلدس_قائمة_كل_فور_ورج": "pybuildkite.builds.Builds.list_all_for_org",
    "بيبويلدكيت_بويلدس_بويلدس_كانسيل_بويلد": "pybuildkite.builds.Builds.cancel_build",
    "بيبويلدكيت_بويلدكيت_بويلدكيت": "pybuildkite.buildkite.Buildkite",
    "بيبويلدكيت_بويلدكيت_بويلدكيت_اجينتس": "pybuildkite.buildkite.Buildkite.agents",
    "بيبويلدكيت_بويلدكيت_بويلدكيت_ارتيفاكتس": "pybuildkite.buildkite.Buildkite.artifacts",
    "بيبويلدكيت_بويلدكيت_بويلدكيت_اكسيس_توكينس": "pybuildkite.buildkite.Buildkite.access_tokens",
    "بيبويلدكيت_بويلدكيت_بويلدكيت_انوتاتيونس": "pybuildkite.buildkite.Buildkite.annotations",
    "بيبويلدكيت_بويلدكيت_بويلدكيت_بويلدس": "pybuildkite.buildkite.Buildkite.builds",
    "بيبويلدكيت_بويلدكيت_بويلدكيت_بيبيلينيس": "pybuildkite.buildkite.Buildkite.pipelines",
    "بيبويلدكيت_بويلدكيت_بويلدكيت_تيمس": "pybuildkite.buildkite.Buildkite.teams",
    "بيبويلدكيت_بويلدكيت_بويلدكيت_جوبس": "pybuildkite.buildkite.Buildkite.jobs",
    "بيبويلدكيت_بويلدكيت_بويلدكيت_ضبط_اكسيس_توكين": "pybuildkite.buildkite.Buildkite.set_access_token",
    "بيبويلدكيت_بويلدكيت_بويلدكيت_ميتا": "pybuildkite.buildkite.Buildkite.meta",
    "بيبويلدكيت_بويلدكيت_بويلدكيت_ورجانيزاتيونس": "pybuildkite.buildkite.Buildkite.organizations",
    "بيبويلدكيت_بويلدكيت_بويلدكيت_وسيرس": "pybuildkite.buildkite.Buildkite.users",
    "بيبويلدكيت_بويلدكيت_بويلدكيت_يموجيس": "pybuildkite.buildkite.Buildkite.emojis",
    "بيبويلدكيت_بيبيلينيس_بيبيلين_استثناء": "pybuildkite.pipelines.PipelineException",
    "بيبويلدكيت_بيبيلينيس_بيبيلينيس": "pybuildkite.pipelines.Pipelines",
    "بيبويلدكيت_بيبيلينيس_بيبيلينيس_إنشاء_بيبيلين": "pybuildkite.pipelines.Pipelines.create_pipeline",
    "بيبويلدكيت_بيبيلينيس_بيبيلينيس_إنشاء_يامل_بيبيلين": "pybuildkite.pipelines.Pipelines.create_yaml_pipeline",
    "بيبويلدكيت_بيبيلينيس_بيبيلينيس_احذف_بيبيلين": "pybuildkite.pipelines.Pipelines.delete_pipeline",
    "بيبويلدكيت_بيبيلينيس_بيبيلينيس_ارتشيف_بيبيلين": "pybuildkite.pipelines.Pipelines.archive_pipeline",
    "بيبويلدكيت_بيبيلينيس_بيبيلينيس_جلب_بيبيلين": "pybuildkite.pipelines.Pipelines.get_pipeline",
    "بيبويلدكيت_بيبيلينيس_بيبيلينيس_حدّث_بيبيلين": "pybuildkite.pipelines.Pipelines.update_pipeline",
    "بيبويلدكيت_بيبيلينيس_بيبيلينيس_قائمة_بيبيلينيس": "pybuildkite.pipelines.Pipelines.list_pipelines",
    "بيبويلدكيت_بيبيلينيس_بيبيلينيس_ونارتشيف_بيبيلين": "pybuildkite.pipelines.Pipelines.unarchive_pipeline",
    "بيبويلدكيت_تيمس_تيمس": "pybuildkite.teams.Teams",
    "بيبويلدكيت_تيمس_تيمس_قائمة_تيمس": "pybuildkite.teams.Teams.list_teams",
    "بيبويلدكيت_جوبس_جوبس": "pybuildkite.jobs.Jobs",
    "بيبويلدكيت_جوبس_جوبس_إعادة_محاولة_جوب": "pybuildkite.jobs.Jobs.retry_job",
    "بيبويلدكيت_جوبس_جوبس_احذف_جوب_سجل": "pybuildkite.jobs.Jobs.delete_job_log",
    "بيبويلدكيت_جوبس_جوبس_جلب_جوب_سجل": "pybuildkite.jobs.Jobs.get_job_log",
    "بيبويلدكيت_جوبس_جوبس_جلب_جوب_ينفيرونمينت_فاريابليس": "pybuildkite.jobs.Jobs.get_job_environment_variables",
    "بيبويلدكيت_جوبس_جوبس_ونبلوك_جوب": "pybuildkite.jobs.Jobs.unblock_job",
    "بيبويلدكيت_جوبس_سجل_فورمات": "pybuildkite.jobs.LogFormat",
    "بيبويلدكيت_ديكوراتورس_ريكويريس_توكين": "pybuildkite.decorators.requires_token",
    "بيبويلدكيت_كلينت_ريسبونس": "pybuildkite.client.Response",
    "بيبويلدكيت_كلينت_ريسبونس_ألحق_باجيناتيون_بيانات": "pybuildkite.client.Response.append_pagination_data",
    "بيبويلدكيت_كلينت_كلينت": "pybuildkite.client.Client",
    "بيبويلدكيت_كلينت_كلينت_احذف": "pybuildkite.client.Client.delete",
    "بيبويلدكيت_كلينت_كلينت_باتش": "pybuildkite.client.Client.patch",
    "بيبويلدكيت_كلينت_كلينت_بوت": "pybuildkite.client.Client.put",
    "بيبويلدكيت_كلينت_كلينت_بوست": "pybuildkite.client.Client.post",
    "بيبويلدكيت_كلينت_كلينت_جلب": "pybuildkite.client.Client.get",
    "بيبويلدكيت_كلينت_كلينت_ريكويست": "pybuildkite.client.Client.request",
    "بيبويلدكيت_كلينت_كلينت_ضبط_كلينت_اكسيس_توكين": "pybuildkite.client.Client.set_client_access_token",
    "بيبويلدكيت_كلينت_كلينت_هل_اكسيس_توكين_ضبط": "pybuildkite.client.Client.is_access_token_set",
    "بيبويلدكيت_ميتا_ميتا": "pybuildkite.meta.Meta",
    "بيبويلدكيت_ميتا_ميتا_جلب_ميتا_ينفورماتيون": "pybuildkite.meta.Meta.get_meta_information",
    "بيبويلدكيت_ورجانيزاتيونس_ورجانيزاتيونس": "pybuildkite.organizations.Organizations",
    "بيبويلدكيت_ورجانيزاتيونس_ورجانيزاتيونس_جلب_ورج": "pybuildkite.organizations.Organizations.get_org",
    "بيبويلدكيت_ورجانيزاتيونس_ورجانيزاتيونس_قائمة_كل": "pybuildkite.organizations.Organizations.list_all",
    "بيبويلدكيت_وسيرس_وسيرس": "pybuildkite.users.Users",
    "بيبويلدكيت_وسيرس_وسيرس_جلب_كورينت_وسير": "pybuildkite.users.Users.get_current_user",
    "بيبويلدكيت_يكسيبتيونس_بويلد_حالة_نوت_A_قائمة": "pybuildkite.exceptions.BuildStateNotAList",
    "بيبويلدكيت_يكسيبتيونس_نو_اكسيس_توكين_استثناء": "pybuildkite.exceptions.NoAcccessTokenException",
    "بيبويلدكيت_يكسيبتيونس_نوت_فاليد_بويلد_حالة": "pybuildkite.exceptions.NotValidBuildState",
    "بيبويلدكيت_يكسيبتيونس_نوت_فاليد_تاريخ_وقت": "pybuildkite.exceptions.NotValidDateTime",
    "بيبويلدكيت_يموجيس_يموجيس": "pybuildkite.emojis.Emojis",
    "بيبويلدكيت_يموجيس_يموجيس_قائمة_يموجيس": "pybuildkite.emojis.Emojis.list_emojis",
}

PYBUILDKITE_CONSTS = {
}

IMPORT_MODULES = ['pybuildkite', 'pybuildkite.access_tokens', 'pybuildkite.agents', 'pybuildkite.annotations', 'pybuildkite.artifacts', 'pybuildkite.buildkite', 'pybuildkite.builds', 'pybuildkite.client', 'pybuildkite.decorators', 'pybuildkite.emojis', 'pybuildkite.exceptions', 'pybuildkite.jobs', 'pybuildkite.meta', 'pybuildkite.organizations', 'pybuildkite.pipelines', 'pybuildkite.teams', 'pybuildkite.users']
IMPORT_CHECK = r"(?<![\w.])(?:pybuildkite)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYBUILDKITE_HELP = [
    "# pybuildkite - مكتبة pybuildkite للغة APL",
]

_PYBUILDKITE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pybuildkite_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYBUILDKITE_CONSTS:
        return PYBUILDKITE_CONSTS[word]
    if word in PYBUILDKITE_FUNCS:
        return PYBUILDKITE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYBUILDKITE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYBUILDKITE_TOKEN.sub(_pybuildkite_replace, text)
