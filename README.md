# مكتبة pybuildkite للغة APL

مكتبة pybuildkite للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pybuildkite`.

## التثبيت

```
عمار مكتبة تحميل pybuildkite
```

أو من داخل مشروعك:

```apl
استورد pybuildkite
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pybuildkite`، فلازم تكون متسطبة:

```
pip install pybuildkite
```

## الكلمات اللي بتضيفها

**82 عنصراً عربياً** (الدوال: 82، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيبويلدكيت_اجينتس_اجينتس` | `pybuildkite.agents.Agents` | دالة |
| `بيبويلدكيت_اجينتس_اجينتس_إيقاف_اجينت` | `pybuildkite.agents.Agents.stop_agent` | دالة |
| `بيبويلدكيت_اجينتس_اجينتس_جلب_اجينت` | `pybuildkite.agents.Agents.get_agent` | دالة |
| `بيبويلدكيت_اجينتس_اجينتس_قائمة_كل` | `pybuildkite.agents.Agents.list_all` | دالة |
| `بيبويلدكيت_ارتيفاكتس_ارتيفاكتس` | `pybuildkite.artifacts.Artifacts` | دالة |
| `بيبويلدكيت_ارتيفاكتس_ارتيفاكتس_جلب_ارتيفاكت` | `pybuildkite.artifacts.Artifacts.get_artifact` | دالة |
| `بيبويلدكيت_ارتيفاكتس_ارتيفاكتس_دونلود_ارتيفاكت` | `pybuildkite.artifacts.Artifacts.download_artifact` | دالة |
| `بيبويلدكيت_ارتيفاكتس_ارتيفاكتس_قائمة_ارتيفاكتس_فور_بويلد` | `pybuildkite.artifacts.Artifacts.list_artifacts_for_build` | دالة |
| `بيبويلدكيت_ارتيفاكتس_ارتيفاكتس_قائمة_ارتيفاكتس_فور_جوب` | `pybuildkite.artifacts.Artifacts.list_artifacts_for_job` | دالة |
| `بيبويلدكيت_اكسيس_توكينس_اكسيس_توكينس` | `pybuildkite.access_tokens.AccessTokens` | دالة |
| `بيبويلدكيت_اكسيس_توكينس_اكسيس_توكينس_جلب_توكين` | `pybuildkite.access_tokens.AccessTokens.get_token` | دالة |
| `بيبويلدكيت_اكسيس_توكينس_اكسيس_توكينس_ريفوك_توكين` | `pybuildkite.access_tokens.AccessTokens.revoke_token` | دالة |
| `بيبويلدكيت_انوتاتيونس_انوتاتيونس` | `pybuildkite.annotations.Annotations` | دالة |
| `بيبويلدكيت_انوتاتيونس_انوتاتيونس_قائمة_انوتاتيونس` | `pybuildkite.annotations.Annotations.list_annotations` | دالة |
| `بيبويلدكيت_بويلدس_بويلد_حالة` | `pybuildkite.builds.BuildState` | دالة |
| `بيبويلدكيت_بويلدس_بويلد_كويري_بارامس` | `pybuildkite.builds.BuildQueryParams` | دالة |
| `بيبويلدكيت_بويلدس_بويلدس` | `pybuildkite.builds.Builds` | دالة |
| `بيبويلدكيت_بويلدس_بويلدس_إنشاء_بويلد` | `pybuildkite.builds.Builds.create_build` | دالة |
| `بيبويلدكيت_بويلدس_بويلدس_جلب_بويلد_حسب_رقم` | `pybuildkite.builds.Builds.get_build_by_number` | دالة |
| `بيبويلدكيت_بويلدس_بويلدس_ريبويلد_بويلد` | `pybuildkite.builds.Builds.rebuild_build` | دالة |
| `بيبويلدكيت_بويلدس_بويلدس_قائمة_كل` | `pybuildkite.builds.Builds.list_all` | دالة |
| `بيبويلدكيت_بويلدس_بويلدس_قائمة_كل_فور_بيبيلين` | `pybuildkite.builds.Builds.list_all_for_pipeline` | دالة |
| `بيبويلدكيت_بويلدس_بويلدس_قائمة_كل_فور_ورج` | `pybuildkite.builds.Builds.list_all_for_org` | دالة |
| `بيبويلدكيت_بويلدس_بويلدس_كانسيل_بويلد` | `pybuildkite.builds.Builds.cancel_build` | دالة |
| `بيبويلدكيت_بويلدكيت_بويلدكيت` | `pybuildkite.buildkite.Buildkite` | دالة |
| `بيبويلدكيت_بويلدكيت_بويلدكيت_اجينتس` | `pybuildkite.buildkite.Buildkite.agents` | دالة |
| `بيبويلدكيت_بويلدكيت_بويلدكيت_ارتيفاكتس` | `pybuildkite.buildkite.Buildkite.artifacts` | دالة |
| `بيبويلدكيت_بويلدكيت_بويلدكيت_اكسيس_توكينس` | `pybuildkite.buildkite.Buildkite.access_tokens` | دالة |
| `بيبويلدكيت_بويلدكيت_بويلدكيت_انوتاتيونس` | `pybuildkite.buildkite.Buildkite.annotations` | دالة |
| `بيبويلدكيت_بويلدكيت_بويلدكيت_بويلدس` | `pybuildkite.buildkite.Buildkite.builds` | دالة |
| `بيبويلدكيت_بويلدكيت_بويلدكيت_بيبيلينيس` | `pybuildkite.buildkite.Buildkite.pipelines` | دالة |
| `بيبويلدكيت_بويلدكيت_بويلدكيت_تيمس` | `pybuildkite.buildkite.Buildkite.teams` | دالة |
| `بيبويلدكيت_بويلدكيت_بويلدكيت_جوبس` | `pybuildkite.buildkite.Buildkite.jobs` | دالة |
| `بيبويلدكيت_بويلدكيت_بويلدكيت_ضبط_اكسيس_توكين` | `pybuildkite.buildkite.Buildkite.set_access_token` | دالة |
| `بيبويلدكيت_بويلدكيت_بويلدكيت_ميتا` | `pybuildkite.buildkite.Buildkite.meta` | دالة |
| `بيبويلدكيت_بويلدكيت_بويلدكيت_ورجانيزاتيونس` | `pybuildkite.buildkite.Buildkite.organizations` | دالة |
| `بيبويلدكيت_بويلدكيت_بويلدكيت_وسيرس` | `pybuildkite.buildkite.Buildkite.users` | دالة |
| `بيبويلدكيت_بويلدكيت_بويلدكيت_يموجيس` | `pybuildkite.buildkite.Buildkite.emojis` | دالة |
| `بيبويلدكيت_بيبيلينيس_بيبيلين_استثناء` | `pybuildkite.pipelines.PipelineException` | دالة |
| `بيبويلدكيت_بيبيلينيس_بيبيلينيس` | `pybuildkite.pipelines.Pipelines` | دالة |
| `بيبويلدكيت_بيبيلينيس_بيبيلينيس_إنشاء_بيبيلين` | `pybuildkite.pipelines.Pipelines.create_pipeline` | دالة |
| `بيبويلدكيت_بيبيلينيس_بيبيلينيس_إنشاء_يامل_بيبيلين` | `pybuildkite.pipelines.Pipelines.create_yaml_pipeline` | دالة |
| `بيبويلدكيت_بيبيلينيس_بيبيلينيس_احذف_بيبيلين` | `pybuildkite.pipelines.Pipelines.delete_pipeline` | دالة |
| `بيبويلدكيت_بيبيلينيس_بيبيلينيس_ارتشيف_بيبيلين` | `pybuildkite.pipelines.Pipelines.archive_pipeline` | دالة |
| `بيبويلدكيت_بيبيلينيس_بيبيلينيس_جلب_بيبيلين` | `pybuildkite.pipelines.Pipelines.get_pipeline` | دالة |
| `بيبويلدكيت_بيبيلينيس_بيبيلينيس_حدّث_بيبيلين` | `pybuildkite.pipelines.Pipelines.update_pipeline` | دالة |
| `بيبويلدكيت_بيبيلينيس_بيبيلينيس_قائمة_بيبيلينيس` | `pybuildkite.pipelines.Pipelines.list_pipelines` | دالة |
| `بيبويلدكيت_بيبيلينيس_بيبيلينيس_ونارتشيف_بيبيلين` | `pybuildkite.pipelines.Pipelines.unarchive_pipeline` | دالة |
| `بيبويلدكيت_تيمس_تيمس` | `pybuildkite.teams.Teams` | دالة |
| `بيبويلدكيت_تيمس_تيمس_قائمة_تيمس` | `pybuildkite.teams.Teams.list_teams` | دالة |
| `بيبويلدكيت_جوبس_جوبس` | `pybuildkite.jobs.Jobs` | دالة |
| `بيبويلدكيت_جوبس_جوبس_إعادة_محاولة_جوب` | `pybuildkite.jobs.Jobs.retry_job` | دالة |
| `بيبويلدكيت_جوبس_جوبس_احذف_جوب_سجل` | `pybuildkite.jobs.Jobs.delete_job_log` | دالة |
| `بيبويلدكيت_جوبس_جوبس_جلب_جوب_سجل` | `pybuildkite.jobs.Jobs.get_job_log` | دالة |
| `بيبويلدكيت_جوبس_جوبس_جلب_جوب_ينفيرونمينت_فاريابليس` | `pybuildkite.jobs.Jobs.get_job_environment_variables` | دالة |
| `بيبويلدكيت_جوبس_جوبس_ونبلوك_جوب` | `pybuildkite.jobs.Jobs.unblock_job` | دالة |
| `بيبويلدكيت_جوبس_سجل_فورمات` | `pybuildkite.jobs.LogFormat` | دالة |
| `بيبويلدكيت_ديكوراتورس_ريكويريس_توكين` | `pybuildkite.decorators.requires_token` | دالة |
| `بيبويلدكيت_كلينت_ريسبونس` | `pybuildkite.client.Response` | دالة |
| `بيبويلدكيت_كلينت_ريسبونس_ألحق_باجيناتيون_بيانات` | `pybuildkite.client.Response.append_pagination_data` | دالة |
| `بيبويلدكيت_كلينت_كلينت` | `pybuildkite.client.Client` | دالة |
| `بيبويلدكيت_كلينت_كلينت_احذف` | `pybuildkite.client.Client.delete` | دالة |
| `بيبويلدكيت_كلينت_كلينت_باتش` | `pybuildkite.client.Client.patch` | دالة |
| `بيبويلدكيت_كلينت_كلينت_بوت` | `pybuildkite.client.Client.put` | دالة |
| `بيبويلدكيت_كلينت_كلينت_بوست` | `pybuildkite.client.Client.post` | دالة |
| `بيبويلدكيت_كلينت_كلينت_جلب` | `pybuildkite.client.Client.get` | دالة |
| `بيبويلدكيت_كلينت_كلينت_ريكويست` | `pybuildkite.client.Client.request` | دالة |
| `بيبويلدكيت_كلينت_كلينت_ضبط_كلينت_اكسيس_توكين` | `pybuildkite.client.Client.set_client_access_token` | دالة |
| `بيبويلدكيت_كلينت_كلينت_هل_اكسيس_توكين_ضبط` | `pybuildkite.client.Client.is_access_token_set` | دالة |
| `بيبويلدكيت_ميتا_ميتا` | `pybuildkite.meta.Meta` | دالة |
| `بيبويلدكيت_ميتا_ميتا_جلب_ميتا_ينفورماتيون` | `pybuildkite.meta.Meta.get_meta_information` | دالة |
| `بيبويلدكيت_ورجانيزاتيونس_ورجانيزاتيونس` | `pybuildkite.organizations.Organizations` | دالة |
| `بيبويلدكيت_ورجانيزاتيونس_ورجانيزاتيونس_جلب_ورج` | `pybuildkite.organizations.Organizations.get_org` | دالة |
| `بيبويلدكيت_ورجانيزاتيونس_ورجانيزاتيونس_قائمة_كل` | `pybuildkite.organizations.Organizations.list_all` | دالة |
| `بيبويلدكيت_وسيرس_وسيرس` | `pybuildkite.users.Users` | دالة |
| `بيبويلدكيت_وسيرس_وسيرس_جلب_كورينت_وسير` | `pybuildkite.users.Users.get_current_user` | دالة |
| `بيبويلدكيت_يكسيبتيونس_بويلد_حالة_نوت_A_قائمة` | `pybuildkite.exceptions.BuildStateNotAList` | دالة |
| `بيبويلدكيت_يكسيبتيونس_نو_اكسيس_توكين_استثناء` | `pybuildkite.exceptions.NoAcccessTokenException` | دالة |
| `بيبويلدكيت_يكسيبتيونس_نوت_فاليد_بويلد_حالة` | `pybuildkite.exceptions.NotValidBuildState` | دالة |
| `بيبويلدكيت_يكسيبتيونس_نوت_فاليد_تاريخ_وقت` | `pybuildkite.exceptions.NotValidDateTime` | دالة |
| `بيبويلدكيت_يموجيس_يموجيس` | `pybuildkite.emojis.Emojis` | دالة |
| `بيبويلدكيت_يموجيس_يموجيس_قائمة_يموجيس` | `pybuildkite.emojis.Emojis.list_emojis` | دالة |
