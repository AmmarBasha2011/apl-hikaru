Last updated: 2026-12-20

# مكتبة hikaru للغة APL

مكتبة hikaru للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `hikaru`.

## التثبيت

```
عمار مكتبة تحميل hikaru
```

أو من داخل مشروعك:

```apl
استورد hikaru
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `hikaru`، فلازم تكون متسطبة:

```
pip install hikaru-core
```

## الكلمات اللي بتضيفها

**145 عنصراً عربياً** (الدوال: 123، الثوابت: 22).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هيكارو_اب_اب_واتشير` | `hikaru.app.AppWatcher` | دالة |
| `هيكارو_اب_ابليكاتيون` | `hikaru.app.Application` | دالة |
| `هيكارو_اب_ابليكاتيون_إنشاء` | `hikaru.app.Application.create` | دالة |
| `هيكارو_اب_ابليكاتيون_احذف` | `hikaru.app.Application.delete` | دالة |
| `هيكارو_اب_ابليكاتيون_ادفيس_بلان` | `hikaru.app.Application.advise_plan` | دالة |
| `هيكارو_اب_ابليكاتيون_اقرأ` | `hikaru.app.Application.read` | دالة |
| `هيكارو_اب_ابليكاتيون_جد_حسب_اسم` | `hikaru.app.Application.find_by_name` | دالة |
| `هيكارو_اب_ابليكاتيون_جد_وسيس_من_كلاس` | `hikaru.app.Application.find_uses_of_class` | دالة |
| `هيكارو_اب_ابليكاتيون_جلب_جسون` | `hikaru.app.Application.get_json` | دالة |
| `هيكارو_اب_ابليكاتيون_جلب_كلين_قاموس` | `hikaru.app.Application.get_clean_dict` | دالة |
| `هيكارو_اب_ابليكاتيون_جلب_نوع_وارنينجس` | `hikaru.app.Application.get_type_warnings` | دالة |
| `هيكارو_اب_ابليكاتيون_جلب_يامل` | `hikaru.app.Application.get_yaml` | دالة |
| `هيكارو_اب_ابليكاتيون_جلب_يمبتي_ينستانك` | `hikaru.app.Application.get_empty_instance` | دالة |
| `هيكارو_اب_ابليكاتيون_حدّث` | `hikaru.app.Application.update` | دالة |
| `هيكارو_اب_ابليكاتيون_دوب` | `hikaru.app.Application.dup` | دالة |
| `هيكارو_اب_ابليكاتيون_ديف` | `hikaru.app.Application.diff` | دالة |
| `هيكارو_اب_ابليكاتيون_ريبورت` | `hikaru.app.Application.report` | دالة |
| `هيكارو_اب_ابليكاتيون_ضبط_ريبورتير` | `hikaru.app.Application.set_reporter` | دالة |
| `هيكارو_اب_ابليكاتيون_فروم_جسون` | `hikaru.app.Application.from_json` | دالة |
| `هيكارو_اب_ابليكاتيون_فروم_قاموس` | `hikaru.app.Application.from_dict` | دالة |
| `هيكارو_اب_ابليكاتيون_فروم_يامل` | `hikaru.app.Application.from_yaml` | دالة |
| `هيكارو_اب_ابليكاتيون_كرر_فيلدس` | `hikaru.app.Application.iterate_fields` | دالة |
| `هيكارو_اب_ابليكاتيون_ميرج` | `hikaru.app.Application.merge` | دالة |
| `هيكارو_اب_ابليكاتيون_وبجيكت_عند_مسار` | `hikaru.app.Application.object_at_path` | دالة |
| `هيكارو_اب_جلب_اب_رسرك_اتر_انوتاتيون_مفتاح` | `hikaru.app.get_app_rsrc_attr_annotation_key` | دالة |
| `هيكارو_اب_جلب_اب_ينستانك_لابيل_مفتاح` | `hikaru.app.get_app_instance_label_key` | دالة |
| `هيكارو_اب_جلب_لابيل_سيليكتور_فور_ينستانك_يد` | `hikaru.app.get_label_selector_for_instance_id` | دالة |
| `هيكارو_اب_ريبورتير` | `hikaru.app.Reporter` | دالة |
| `هيكارو_اب_ريبورتير_ادفيس_بلان` | `hikaru.app.Reporter.advise_plan` | دالة |
| `هيكارو_اب_ريبورتير_ريبورت` | `hikaru.app.Reporter.report` | دالة |
| `هيكارو_اب_ريبورتير_شاولد_ابورت` | `hikaru.app.Reporter.should_abort` | دالة |
| `هيكارو_اب_ريساورك_اسم_مطابقات_ميتاداتا` | `hikaru.app.resource_name_matches_metadata` | دالة |
| `هيكارو_اب_ريكورد_ريساورك_ميتاداتا` | `hikaru.app.record_resource_metadata` | دالة |
| `هيكارو_اب_ضبط_اب_رسرك_اتر_انوتاتيون_مفتاح` | `hikaru.app.set_app_rsrc_attr_annotation_key` | دالة |
| `هيكارو_اب_ضبط_اب_ينستانك_لابيل_مفتاح` | `hikaru.app.set_app_instance_label_key` | دالة |
| `هيكارو_اب_ضبط_جلوبال_اب_ينستانك_لابيل_مفتاح` | `hikaru.app.set_global_app_instance_label_key` | دالة |
| `هيكارو_اب_ضبط_جلوبال_رسرك_اتر_انوتاتيون_مفتاح` | `hikaru.app.set_global_rsrc_attr_annotation_key` | دالة |
| `هيكارو_اب_فيلد_معلومات` | `hikaru.app.FieldInfo` | دالة |
| `هيكارو_تويكس_ه_2_ك_ترانسلات` | `hikaru.tweaks.h2kc_translate` | دالة |
| `هيكارو_تويكس_ه_2_ك_جلب_ترانسلاتور` | `hikaru.tweaks.h2kc_get_translator` | دالة |
| `هيكارو_جينيرات_أضف_ديبريكاتيونس_فور_ريليس` | `hikaru.generate.add_deprecations_for_release` | دالة |
| `هيكارو_جينيرات_جلب_بروسيسورس` | `hikaru.generate.get_processors` | دالة |
| `هيكارو_جينيرات_جلب_بيثون_ساورك` | `hikaru.generate.get_python_source` | دالة |
| `هيكارو_جينيرات_جلب_جسون` | `hikaru.generate.get_json` | دالة |
| `هيكارو_جينيرات_جلب_كلين_قاموس` | `hikaru.generate.get_clean_dict` | دالة |
| `هيكارو_جينيرات_جلب_يامل` | `hikaru.generate.get_yaml` | دالة |
| `هيكارو_جينيرات_حمّل_فول_يامل` | `hikaru.generate.load_full_yaml` | دالة |
| `هيكارو_جينيرات_فروم_جسون` | `hikaru.generate.from_json` | دالة |
| `هيكارو_جينيرات_فروم_قاموس` | `hikaru.generate.from_dict` | دالة |
| `هيكارو_فيرسيون_كيند_جلب_فيرسيون_كيند_كلاس` | `hikaru.version_kind.get_version_kind_class` | دالة |
| `هيكارو_فيرسيون_كيند_ريجيستير_فيرسيون_كيند_كلاس` | `hikaru.version_kind.register_version_kind_class` | دالة |
| `هيكارو_كرد_جلب_كرد_ستشيما` | `hikaru.crd.get_crd_schema` | دالة |
| `هيكارو_كرد_ريجيستير_كرد_كلاس` | `hikaru.crd.register_crd_class` | دالة |
| `هيكارو_كرد_هيكارو_CRD_دوكومينت_ميكسين` | `hikaru.crd.HikaruCRDDocumentMixin` | دالة |
| `هيكارو_كرد_هيكارو_CRD_دوكومينت_ميكسين_إنشاء` | `hikaru.crd.HikaruCRDDocumentMixin.create` | دالة |
| `هيكارو_كرد_هيكارو_CRD_دوكومينت_ميكسين_ابي_استدعاء` | `hikaru.crd.HikaruCRDDocumentMixin.api_call` | دالة |
| `هيكارو_كرد_هيكارو_CRD_دوكومينت_ميكسين_احذف` | `hikaru.crd.HikaruCRDDocumentMixin.delete` | دالة |
| `هيكارو_كرد_هيكارو_CRD_دوكومينت_ميكسين_اقرأ` | `hikaru.crd.HikaruCRDDocumentMixin.read` | دالة |
| `هيكارو_كرد_هيكارو_CRD_دوكومينت_ميكسين_جلب_اديتيونال_واتش_ارجس` | `hikaru.crd.HikaruCRDDocumentMixin.get_additional_watch_args` | دالة |
| `هيكارو_كرد_هيكارو_CRD_دوكومينت_ميكسين_حدّث` | `hikaru.crd.HikaruCRDDocumentMixin.update` | دالة |
| `هيكارو_كوديجين_ميسينج_جلب_بيثون_ساورك` | `hikaru.codegen_missing.get_python_source` | دالة |
| `هيكارو_ميتا_ديف_ديتيل` | `hikaru.meta.DiffDetail` | دالة |
| `هيكارو_ميتا_ديف_نوع` | `hikaru.meta.DiffType` | دالة |
| `هيكارو_ميتا_فيلد_ميتاداتا` | `hikaru.meta.FieldMetadata` | دالة |
| `هيكارو_ميتا_كاتالوج_ينتري` | `hikaru.meta.CatalogEntry` | دالة |
| `هيكارو_ميتا_كوبيرنيتيس_استثناء` | `hikaru.meta.KubernetesException` | دالة |
| `هيكارو_ميتا_نوع_وارنينج` | `hikaru.meta.TypeWarning` | دالة |
| `هيكارو_ميتا_هيكارو_أساس` | `hikaru.meta.HikaruBase` | دالة |
| `هيكارو_ميتا_هيكارو_أساس_إلى_قاموس` | `hikaru.meta.HikaruBase.to_dict` | دالة |
| `هيكارو_ميتا_هيكارو_أساس_اس_بيثون_ساورك` | `hikaru.meta.HikaruBase.as_python_source` | دالة |
| `هيكارو_ميتا_هيكارو_أساس_بروسيس` | `hikaru.meta.HikaruBase.process` | دالة |
| `هيكارو_ميتا_هيكارو_أساس_جد_حسب_اسم` | `hikaru.meta.HikaruBase.find_by_name` | دالة |
| `هيكارو_ميتا_هيكارو_أساس_جلب_نوع_وارنينجس` | `hikaru.meta.HikaruBase.get_type_warnings` | دالة |
| `هيكارو_ميتا_هيكارو_أساس_جلب_يمبتي_ينستانك` | `hikaru.meta.HikaruBase.get_empty_instance` | دالة |
| `هيكارو_ميتا_هيكارو_أساس_دوب` | `hikaru.meta.HikaruBase.dup` | دالة |
| `هيكارو_ميتا_هيكارو_أساس_ديف` | `hikaru.meta.HikaruBase.diff` | دالة |
| `هيكارو_ميتا_هيكارو_أساس_ريبوبولات_كاتالوج` | `hikaru.meta.HikaruBase.repopulate_catalog` | دالة |
| `هيكارو_ميتا_هيكارو_أساس_فروم_يامل` | `hikaru.meta.HikaruBase.from_yaml` | دالة |
| `هيكارو_ميتا_هيكارو_أساس_ميرج` | `hikaru.meta.HikaruBase.merge` | دالة |
| `هيكارو_ميتا_هيكارو_أساس_وبجيكت_عند_مسار` | `hikaru.meta.HikaruBase.object_at_path` | دالة |
| `هيكارو_ميتا_هيكارو_دوكومينت_أساس` | `hikaru.meta.HikaruDocumentBase` | دالة |
| `هيكارو_ميتا_هيكارو_دوكومينت_أساس_امسح_ستاتوس` | `hikaru.meta.HikaruDocumentBase.clear_status` | دالة |
| `هيكارو_ميتا_هيكارو_دوكومينت_أساس_جلب_ستاتوس` | `hikaru.meta.HikaruDocumentBase.get_status` | دالة |
| `هيكارو_ميتا_واتشير_ديسكريبتور` | `hikaru.meta.WatcherDescriptor` | دالة |
| `هيكارو_نامينج_بروسيس_ابي_فيرسيون` | `hikaru.naming.process_api_version` | دالة |
| `هيكارو_نامينج_بروسيس_سواجير_اسم` | `hikaru.naming.process_swagger_name` | دالة |
| `هيكارو_نامينج_جلب_افتراضي_ريليس` | `hikaru.naming.get_default_release` | دالة |
| `هيكارو_نامينج_ضبط_افتراضي_ريليس` | `hikaru.naming.set_default_release` | دالة |
| `هيكارو_نامينج_ضبط_جلوبال_افتراضي_ريليس` | `hikaru.naming.set_global_default_release` | دالة |
| `هيكارو_نامينج_فول_سواجير_اسم` | `hikaru.naming.full_swagger_name` | دالة |
| `هيكارو_نامينج_كاميل_إلى_بيب_8` | `hikaru.naming.camel_to_pep8` | دالة |
| `هيكارو_نامينج_ماك_سواجير_اسم` | `hikaru.naming.make_swagger_name` | دالة |
| `هيكارو_واتش_أساس_واتشير` | `hikaru.watch.BaseWatcher` | دالة |
| `هيكارو_واتش_أساس_واتشير_إيقاف` | `hikaru.watch.BaseWatcher.stop` | دالة |
| `هيكارو_واتش_أساس_واتشير_بدء` | `hikaru.watch.BaseWatcher.start` | دالة |
| `هيكارو_واتش_أساس_واتشير_تدفق` | `hikaru.watch.BaseWatcher.stream` | دالة |
| `هيكارو_واتش_أساس_واتشير_يسرونينج` | `hikaru.watch.BaseWatcher.isrunning` | دالة |
| `هيكارو_واتش_مولتيبليكسينج_واتشير` | `hikaru.watch.MultiplexingWatcher` | دالة |
| `هيكارو_واتش_مولتيبليكسينج_واتشير_أضف_واتشير` | `hikaru.watch.MultiplexingWatcher.add_watcher` | دالة |
| `هيكارو_واتش_مولتيبليكسينج_واتشير_إيقاف` | `hikaru.watch.MultiplexingWatcher.stop` | دالة |
| `هيكارو_واتش_مولتيبليكسينج_واتشير_تدفق` | `hikaru.watch.MultiplexingWatcher.stream` | دالة |
| `هيكارو_واتش_مولتيبليكسينج_واتشير_ديل_واتشير` | `hikaru.watch.MultiplexingWatcher.del_watcher` | دالة |
| `هيكارو_واتش_واتش_يفينت` | `hikaru.watch.WatchEvent` | دالة |
| `هيكارو_واتش_واتشير` | `hikaru.watch.Watcher` | دالة |
| `هيكارو_واتش_واتشير_إيقاف` | `hikaru.watch.Watcher.stop` | دالة |
| `هيكارو_واتش_واتشير_تدفق` | `hikaru.watch.Watcher.stream` | دالة |
| `هيكارو_واتش_واتشير_حدّث_ريساورك_فيرسيون` | `hikaru.watch.Watcher.update_resource_version` | دالة |
| `هيكارو_واتش_واتشير_كورينت_ريساورك_فيرسيون` | `hikaru.watch.Watcher.current_resource_version` | دالة |
| `هيكارو_وتيلس_بارام_سبيك` | `hikaru.utils.ParamSpec` | دالة |
| `هيكارو_وتيلس_بارام_سبيك_جلب_اسم` | `hikaru.utils.ParamSpec.get_name` | دالة |
| `هيكارو_وتيلس_بارام_سبيك_جلب_افتراضي` | `hikaru.utils.ParamSpec.get_default` | دالة |
| `هيكارو_وتيلس_بارام_سبيك_جلب_نوع` | `hikaru.utils.ParamSpec.get_type` | دالة |
| `هيكارو_وتيلس_بارام_سبيك_يملك_افتراضي` | `hikaru.utils.ParamSpec.has_default` | دالة |
| `هيكارو_وتيلس_جلب_هكت` | `hikaru.utils.get_hct` | دالة |
| `هيكارو_وتيلس_رولباك_كم` | `hikaru.utils.rollback_cm` | دالة |
| `هيكارو_وتيلس_ريسبونس` | `hikaru.utils.Response` | دالة |
| `هيكارو_وتيلس_ريسبونس_انتظار` | `hikaru.utils.Response.wait` | دالة |
| `هيكارو_وتيلس_ريسبونس_جلب` | `hikaru.utils.Response.get` | دالة |
| `هيكارو_وتيلس_ريسبونس_ريدي` | `hikaru.utils.Response.ready` | دالة |
| `هيكارو_وتيلس_ريسبونس_سوكسيسفول` | `hikaru.utils.Response.successful` | دالة |
| `هيكارو_وتيلس_هيكارو_كالابل_تيبير` | `hikaru.utils.HikaruCallableTyper` | دالة |
| `هيكارو_وتيلس_هيكارو_كالابل_تيبير_قيم` | `hikaru.utils.HikaruCallableTyper.values` | دالة |
| `هيكارو_وتيلس_هيكارو_كالابل_تيبير_يملك_بارام` | `hikaru.utils.HikaruCallableTyper.has_param` | دالة |
| `هيكارو_اب_ريبورتير_APP_DONE_بروسيسينج` | `hikaru.app.Reporter.APP_DONE_PROCESSING` | ثابت |
| `هيكارو_اب_ريبورتير_APP_START_بروسيسينج` | `hikaru.app.Reporter.APP_START_PROCESSING` | ثابت |
| `هيكارو_اب_ريبورتير_RSRC_DONE_بروسيسينج` | `hikaru.app.Reporter.RSRC_DONE_PROCESSING` | ثابت |
| `هيكارو_اب_ريبورتير_RSRC_ERROR` | `hikaru.app.Reporter.RSRC_ERROR` | ثابت |
| `هيكارو_اب_ريبورتير_RSRC_READ_OP` | `hikaru.app.Reporter.RSRC_READ_OP` | ثابت |
| `هيكارو_اب_ريبورتير_RSRC_START_بروسيسينج` | `hikaru.app.Reporter.RSRC_START_PROCESSING` | ثابت |
| `هيكارو_اب_ريبورتير_RSRC_إنشاء_OP` | `hikaru.app.Reporter.RSRC_CREATE_OP` | ثابت |
| `هيكارو_اب_ريبورتير_RSRC_احذف_OP` | `hikaru.app.Reporter.RSRC_DELETE_OP` | ثابت |
| `هيكارو_اب_ريبورتير_RSRC_تشانجينج` | `hikaru.app.Reporter.RSRC_CHANGING` | ثابت |
| `هيكارو_اب_ريبورتير_RSRC_حدّث_OP` | `hikaru.app.Reporter.RSRC_UPDATE_OP` | ثابت |
| `هيكارو_ميتا_فيلد_ميتاداتا_ENUM_KEY` | `hikaru.meta.FieldMetadata.ENUM_KEY` | ثابت |
| `هيكارو_ميتا_فيلد_ميتاداتا_EX_MAX_KEY` | `hikaru.meta.FieldMetadata.EX_MAX_KEY` | ثابت |
| `هيكارو_ميتا_فيلد_ميتاداتا_EX_MIN_KEY` | `hikaru.meta.FieldMetadata.EX_MIN_KEY` | ثابت |
| `هيكارو_ميتا_فيلد_ميتاداتا_MAX_ITEMS_KEY` | `hikaru.meta.FieldMetadata.MAX_ITEMS_KEY` | ثابت |
| `هيكارو_ميتا_فيلد_ميتاداتا_MAX_KEY` | `hikaru.meta.FieldMetadata.MAX_KEY` | ثابت |
| `هيكارو_ميتا_فيلد_ميتاداتا_MIN_ITEMS_KEY` | `hikaru.meta.FieldMetadata.MIN_ITEMS_KEY` | ثابت |
| `هيكارو_ميتا_فيلد_ميتاداتا_MIN_KEY` | `hikaru.meta.FieldMetadata.MIN_KEY` | ثابت |
| `هيكارو_ميتا_فيلد_ميتاداتا_باتيرن_KEY` | `hikaru.meta.FieldMetadata.PATTERN_KEY` | ثابت |
| `هيكارو_ميتا_فيلد_ميتاداتا_ديسكريبتيون_KEY` | `hikaru.meta.FieldMetadata.DESCRIPTION_KEY` | ثابت |
| `هيكارو_ميتا_فيلد_ميتاداتا_فريد_ITEMS_KEY` | `hikaru.meta.FieldMetadata.UNIQUE_ITEMS_KEY` | ثابت |
| `هيكارو_ميتا_فيلد_ميتاداتا_فورمات_KEY` | `hikaru.meta.FieldMetadata.FORMAT_KEY` | ثابت |
| `هيكارو_ميتا_فيلد_ميتاداتا_مولتيبل_OF_KEY` | `hikaru.meta.FieldMetadata.MULTIPLE_OF_KEY` | ثابت |
