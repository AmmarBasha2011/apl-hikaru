"""مولّد تلقائياً — مكتبة hikaru لـ APL.

مكتبة hikaru للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hikaru، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HIKARU_FUNCS = {
    "هيكارو_اب_اب_واتشير": "hikaru.app.AppWatcher",
    "هيكارو_اب_ابليكاتيون": "hikaru.app.Application",
    "هيكارو_اب_ابليكاتيون_إنشاء": "hikaru.app.Application.create",
    "هيكارو_اب_ابليكاتيون_احذف": "hikaru.app.Application.delete",
    "هيكارو_اب_ابليكاتيون_ادفيس_بلان": "hikaru.app.Application.advise_plan",
    "هيكارو_اب_ابليكاتيون_اقرأ": "hikaru.app.Application.read",
    "هيكارو_اب_ابليكاتيون_جد_حسب_اسم": "hikaru.app.Application.find_by_name",
    "هيكارو_اب_ابليكاتيون_جد_وسيس_من_كلاس": "hikaru.app.Application.find_uses_of_class",
    "هيكارو_اب_ابليكاتيون_جلب_جسون": "hikaru.app.Application.get_json",
    "هيكارو_اب_ابليكاتيون_جلب_كلين_قاموس": "hikaru.app.Application.get_clean_dict",
    "هيكارو_اب_ابليكاتيون_جلب_نوع_وارنينجس": "hikaru.app.Application.get_type_warnings",
    "هيكارو_اب_ابليكاتيون_جلب_يامل": "hikaru.app.Application.get_yaml",
    "هيكارو_اب_ابليكاتيون_جلب_يمبتي_ينستانك": "hikaru.app.Application.get_empty_instance",
    "هيكارو_اب_ابليكاتيون_حدّث": "hikaru.app.Application.update",
    "هيكارو_اب_ابليكاتيون_دوب": "hikaru.app.Application.dup",
    "هيكارو_اب_ابليكاتيون_ديف": "hikaru.app.Application.diff",
    "هيكارو_اب_ابليكاتيون_ريبورت": "hikaru.app.Application.report",
    "هيكارو_اب_ابليكاتيون_ضبط_ريبورتير": "hikaru.app.Application.set_reporter",
    "هيكارو_اب_ابليكاتيون_فروم_جسون": "hikaru.app.Application.from_json",
    "هيكارو_اب_ابليكاتيون_فروم_قاموس": "hikaru.app.Application.from_dict",
    "هيكارو_اب_ابليكاتيون_فروم_يامل": "hikaru.app.Application.from_yaml",
    "هيكارو_اب_ابليكاتيون_كرر_فيلدس": "hikaru.app.Application.iterate_fields",
    "هيكارو_اب_ابليكاتيون_ميرج": "hikaru.app.Application.merge",
    "هيكارو_اب_ابليكاتيون_وبجيكت_عند_مسار": "hikaru.app.Application.object_at_path",
    "هيكارو_اب_جلب_اب_رسرك_اتر_انوتاتيون_مفتاح": "hikaru.app.get_app_rsrc_attr_annotation_key",
    "هيكارو_اب_جلب_اب_ينستانك_لابيل_مفتاح": "hikaru.app.get_app_instance_label_key",
    "هيكارو_اب_جلب_لابيل_سيليكتور_فور_ينستانك_يد": "hikaru.app.get_label_selector_for_instance_id",
    "هيكارو_اب_ريبورتير": "hikaru.app.Reporter",
    "هيكارو_اب_ريبورتير_ادفيس_بلان": "hikaru.app.Reporter.advise_plan",
    "هيكارو_اب_ريبورتير_ريبورت": "hikaru.app.Reporter.report",
    "هيكارو_اب_ريبورتير_شاولد_ابورت": "hikaru.app.Reporter.should_abort",
    "هيكارو_اب_ريساورك_اسم_مطابقات_ميتاداتا": "hikaru.app.resource_name_matches_metadata",
    "هيكارو_اب_ريكورد_ريساورك_ميتاداتا": "hikaru.app.record_resource_metadata",
    "هيكارو_اب_ضبط_اب_رسرك_اتر_انوتاتيون_مفتاح": "hikaru.app.set_app_rsrc_attr_annotation_key",
    "هيكارو_اب_ضبط_اب_ينستانك_لابيل_مفتاح": "hikaru.app.set_app_instance_label_key",
    "هيكارو_اب_ضبط_جلوبال_اب_ينستانك_لابيل_مفتاح": "hikaru.app.set_global_app_instance_label_key",
    "هيكارو_اب_ضبط_جلوبال_رسرك_اتر_انوتاتيون_مفتاح": "hikaru.app.set_global_rsrc_attr_annotation_key",
    "هيكارو_اب_فيلد_معلومات": "hikaru.app.FieldInfo",
    "هيكارو_تويكس_ه_2_ك_ترانسلات": "hikaru.tweaks.h2kc_translate",
    "هيكارو_تويكس_ه_2_ك_جلب_ترانسلاتور": "hikaru.tweaks.h2kc_get_translator",
    "هيكارو_جينيرات_أضف_ديبريكاتيونس_فور_ريليس": "hikaru.generate.add_deprecations_for_release",
    "هيكارو_جينيرات_جلب_بروسيسورس": "hikaru.generate.get_processors",
    "هيكارو_جينيرات_جلب_بيثون_ساورك": "hikaru.generate.get_python_source",
    "هيكارو_جينيرات_جلب_جسون": "hikaru.generate.get_json",
    "هيكارو_جينيرات_جلب_كلين_قاموس": "hikaru.generate.get_clean_dict",
    "هيكارو_جينيرات_جلب_يامل": "hikaru.generate.get_yaml",
    "هيكارو_جينيرات_حمّل_فول_يامل": "hikaru.generate.load_full_yaml",
    "هيكارو_جينيرات_فروم_جسون": "hikaru.generate.from_json",
    "هيكارو_جينيرات_فروم_قاموس": "hikaru.generate.from_dict",
    "هيكارو_فيرسيون_كيند_جلب_فيرسيون_كيند_كلاس": "hikaru.version_kind.get_version_kind_class",
    "هيكارو_فيرسيون_كيند_ريجيستير_فيرسيون_كيند_كلاس": "hikaru.version_kind.register_version_kind_class",
    "هيكارو_كرد_جلب_كرد_ستشيما": "hikaru.crd.get_crd_schema",
    "هيكارو_كرد_ريجيستير_كرد_كلاس": "hikaru.crd.register_crd_class",
    "هيكارو_كرد_هيكارو_CRD_دوكومينت_ميكسين": "hikaru.crd.HikaruCRDDocumentMixin",
    "هيكارو_كرد_هيكارو_CRD_دوكومينت_ميكسين_إنشاء": "hikaru.crd.HikaruCRDDocumentMixin.create",
    "هيكارو_كرد_هيكارو_CRD_دوكومينت_ميكسين_ابي_استدعاء": "hikaru.crd.HikaruCRDDocumentMixin.api_call",
    "هيكارو_كرد_هيكارو_CRD_دوكومينت_ميكسين_احذف": "hikaru.crd.HikaruCRDDocumentMixin.delete",
    "هيكارو_كرد_هيكارو_CRD_دوكومينت_ميكسين_اقرأ": "hikaru.crd.HikaruCRDDocumentMixin.read",
    "هيكارو_كرد_هيكارو_CRD_دوكومينت_ميكسين_جلب_اديتيونال_واتش_ارجس": "hikaru.crd.HikaruCRDDocumentMixin.get_additional_watch_args",
    "هيكارو_كرد_هيكارو_CRD_دوكومينت_ميكسين_حدّث": "hikaru.crd.HikaruCRDDocumentMixin.update",
    "هيكارو_كوديجين_ميسينج_جلب_بيثون_ساورك": "hikaru.codegen_missing.get_python_source",
    "هيكارو_ميتا_ديف_ديتيل": "hikaru.meta.DiffDetail",
    "هيكارو_ميتا_ديف_نوع": "hikaru.meta.DiffType",
    "هيكارو_ميتا_فيلد_ميتاداتا": "hikaru.meta.FieldMetadata",
    "هيكارو_ميتا_كاتالوج_ينتري": "hikaru.meta.CatalogEntry",
    "هيكارو_ميتا_كوبيرنيتيس_استثناء": "hikaru.meta.KubernetesException",
    "هيكارو_ميتا_نوع_وارنينج": "hikaru.meta.TypeWarning",
    "هيكارو_ميتا_هيكارو_أساس": "hikaru.meta.HikaruBase",
    "هيكارو_ميتا_هيكارو_أساس_إلى_قاموس": "hikaru.meta.HikaruBase.to_dict",
    "هيكارو_ميتا_هيكارو_أساس_اس_بيثون_ساورك": "hikaru.meta.HikaruBase.as_python_source",
    "هيكارو_ميتا_هيكارو_أساس_بروسيس": "hikaru.meta.HikaruBase.process",
    "هيكارو_ميتا_هيكارو_أساس_جد_حسب_اسم": "hikaru.meta.HikaruBase.find_by_name",
    "هيكارو_ميتا_هيكارو_أساس_جلب_نوع_وارنينجس": "hikaru.meta.HikaruBase.get_type_warnings",
    "هيكارو_ميتا_هيكارو_أساس_جلب_يمبتي_ينستانك": "hikaru.meta.HikaruBase.get_empty_instance",
    "هيكارو_ميتا_هيكارو_أساس_دوب": "hikaru.meta.HikaruBase.dup",
    "هيكارو_ميتا_هيكارو_أساس_ديف": "hikaru.meta.HikaruBase.diff",
    "هيكارو_ميتا_هيكارو_أساس_ريبوبولات_كاتالوج": "hikaru.meta.HikaruBase.repopulate_catalog",
    "هيكارو_ميتا_هيكارو_أساس_فروم_يامل": "hikaru.meta.HikaruBase.from_yaml",
    "هيكارو_ميتا_هيكارو_أساس_ميرج": "hikaru.meta.HikaruBase.merge",
    "هيكارو_ميتا_هيكارو_أساس_وبجيكت_عند_مسار": "hikaru.meta.HikaruBase.object_at_path",
    "هيكارو_ميتا_هيكارو_دوكومينت_أساس": "hikaru.meta.HikaruDocumentBase",
    "هيكارو_ميتا_هيكارو_دوكومينت_أساس_امسح_ستاتوس": "hikaru.meta.HikaruDocumentBase.clear_status",
    "هيكارو_ميتا_هيكارو_دوكومينت_أساس_جلب_ستاتوس": "hikaru.meta.HikaruDocumentBase.get_status",
    "هيكارو_ميتا_واتشير_ديسكريبتور": "hikaru.meta.WatcherDescriptor",
    "هيكارو_نامينج_بروسيس_ابي_فيرسيون": "hikaru.naming.process_api_version",
    "هيكارو_نامينج_بروسيس_سواجير_اسم": "hikaru.naming.process_swagger_name",
    "هيكارو_نامينج_جلب_افتراضي_ريليس": "hikaru.naming.get_default_release",
    "هيكارو_نامينج_ضبط_افتراضي_ريليس": "hikaru.naming.set_default_release",
    "هيكارو_نامينج_ضبط_جلوبال_افتراضي_ريليس": "hikaru.naming.set_global_default_release",
    "هيكارو_نامينج_فول_سواجير_اسم": "hikaru.naming.full_swagger_name",
    "هيكارو_نامينج_كاميل_إلى_بيب_8": "hikaru.naming.camel_to_pep8",
    "هيكارو_نامينج_ماك_سواجير_اسم": "hikaru.naming.make_swagger_name",
    "هيكارو_واتش_أساس_واتشير": "hikaru.watch.BaseWatcher",
    "هيكارو_واتش_أساس_واتشير_إيقاف": "hikaru.watch.BaseWatcher.stop",
    "هيكارو_واتش_أساس_واتشير_بدء": "hikaru.watch.BaseWatcher.start",
    "هيكارو_واتش_أساس_واتشير_تدفق": "hikaru.watch.BaseWatcher.stream",
    "هيكارو_واتش_أساس_واتشير_يسرونينج": "hikaru.watch.BaseWatcher.isrunning",
    "هيكارو_واتش_مولتيبليكسينج_واتشير": "hikaru.watch.MultiplexingWatcher",
    "هيكارو_واتش_مولتيبليكسينج_واتشير_أضف_واتشير": "hikaru.watch.MultiplexingWatcher.add_watcher",
    "هيكارو_واتش_مولتيبليكسينج_واتشير_إيقاف": "hikaru.watch.MultiplexingWatcher.stop",
    "هيكارو_واتش_مولتيبليكسينج_واتشير_تدفق": "hikaru.watch.MultiplexingWatcher.stream",
    "هيكارو_واتش_مولتيبليكسينج_واتشير_ديل_واتشير": "hikaru.watch.MultiplexingWatcher.del_watcher",
    "هيكارو_واتش_واتش_يفينت": "hikaru.watch.WatchEvent",
    "هيكارو_واتش_واتشير": "hikaru.watch.Watcher",
    "هيكارو_واتش_واتشير_إيقاف": "hikaru.watch.Watcher.stop",
    "هيكارو_واتش_واتشير_تدفق": "hikaru.watch.Watcher.stream",
    "هيكارو_واتش_واتشير_حدّث_ريساورك_فيرسيون": "hikaru.watch.Watcher.update_resource_version",
    "هيكارو_واتش_واتشير_كورينت_ريساورك_فيرسيون": "hikaru.watch.Watcher.current_resource_version",
    "هيكارو_وتيلس_بارام_سبيك": "hikaru.utils.ParamSpec",
    "هيكارو_وتيلس_بارام_سبيك_جلب_اسم": "hikaru.utils.ParamSpec.get_name",
    "هيكارو_وتيلس_بارام_سبيك_جلب_افتراضي": "hikaru.utils.ParamSpec.get_default",
    "هيكارو_وتيلس_بارام_سبيك_جلب_نوع": "hikaru.utils.ParamSpec.get_type",
    "هيكارو_وتيلس_بارام_سبيك_يملك_افتراضي": "hikaru.utils.ParamSpec.has_default",
    "هيكارو_وتيلس_جلب_هكت": "hikaru.utils.get_hct",
    "هيكارو_وتيلس_رولباك_كم": "hikaru.utils.rollback_cm",
    "هيكارو_وتيلس_ريسبونس": "hikaru.utils.Response",
    "هيكارو_وتيلس_ريسبونس_انتظار": "hikaru.utils.Response.wait",
    "هيكارو_وتيلس_ريسبونس_جلب": "hikaru.utils.Response.get",
    "هيكارو_وتيلس_ريسبونس_ريدي": "hikaru.utils.Response.ready",
    "هيكارو_وتيلس_ريسبونس_سوكسيسفول": "hikaru.utils.Response.successful",
    "هيكارو_وتيلس_هيكارو_كالابل_تيبير": "hikaru.utils.HikaruCallableTyper",
    "هيكارو_وتيلس_هيكارو_كالابل_تيبير_قيم": "hikaru.utils.HikaruCallableTyper.values",
    "هيكارو_وتيلس_هيكارو_كالابل_تيبير_يملك_بارام": "hikaru.utils.HikaruCallableTyper.has_param",
}

HIKARU_CONSTS = {
    "هيكارو_اب_ريبورتير_APP_DONE_بروسيسينج": "hikaru.app.Reporter.APP_DONE_PROCESSING",
    "هيكارو_اب_ريبورتير_APP_START_بروسيسينج": "hikaru.app.Reporter.APP_START_PROCESSING",
    "هيكارو_اب_ريبورتير_RSRC_DONE_بروسيسينج": "hikaru.app.Reporter.RSRC_DONE_PROCESSING",
    "هيكارو_اب_ريبورتير_RSRC_ERROR": "hikaru.app.Reporter.RSRC_ERROR",
    "هيكارو_اب_ريبورتير_RSRC_READ_OP": "hikaru.app.Reporter.RSRC_READ_OP",
    "هيكارو_اب_ريبورتير_RSRC_START_بروسيسينج": "hikaru.app.Reporter.RSRC_START_PROCESSING",
    "هيكارو_اب_ريبورتير_RSRC_إنشاء_OP": "hikaru.app.Reporter.RSRC_CREATE_OP",
    "هيكارو_اب_ريبورتير_RSRC_احذف_OP": "hikaru.app.Reporter.RSRC_DELETE_OP",
    "هيكارو_اب_ريبورتير_RSRC_تشانجينج": "hikaru.app.Reporter.RSRC_CHANGING",
    "هيكارو_اب_ريبورتير_RSRC_حدّث_OP": "hikaru.app.Reporter.RSRC_UPDATE_OP",
    "هيكارو_ميتا_فيلد_ميتاداتا_ENUM_KEY": "hikaru.meta.FieldMetadata.ENUM_KEY",
    "هيكارو_ميتا_فيلد_ميتاداتا_EX_MAX_KEY": "hikaru.meta.FieldMetadata.EX_MAX_KEY",
    "هيكارو_ميتا_فيلد_ميتاداتا_EX_MIN_KEY": "hikaru.meta.FieldMetadata.EX_MIN_KEY",
    "هيكارو_ميتا_فيلد_ميتاداتا_MAX_ITEMS_KEY": "hikaru.meta.FieldMetadata.MAX_ITEMS_KEY",
    "هيكارو_ميتا_فيلد_ميتاداتا_MAX_KEY": "hikaru.meta.FieldMetadata.MAX_KEY",
    "هيكارو_ميتا_فيلد_ميتاداتا_MIN_ITEMS_KEY": "hikaru.meta.FieldMetadata.MIN_ITEMS_KEY",
    "هيكارو_ميتا_فيلد_ميتاداتا_MIN_KEY": "hikaru.meta.FieldMetadata.MIN_KEY",
    "هيكارو_ميتا_فيلد_ميتاداتا_باتيرن_KEY": "hikaru.meta.FieldMetadata.PATTERN_KEY",
    "هيكارو_ميتا_فيلد_ميتاداتا_ديسكريبتيون_KEY": "hikaru.meta.FieldMetadata.DESCRIPTION_KEY",
    "هيكارو_ميتا_فيلد_ميتاداتا_فريد_ITEMS_KEY": "hikaru.meta.FieldMetadata.UNIQUE_ITEMS_KEY",
    "هيكارو_ميتا_فيلد_ميتاداتا_فورمات_KEY": "hikaru.meta.FieldMetadata.FORMAT_KEY",
    "هيكارو_ميتا_فيلد_ميتاداتا_مولتيبل_OF_KEY": "hikaru.meta.FieldMetadata.MULTIPLE_OF_KEY",
}

IMPORT_MODULES = ['hikaru', 'hikaru.app', 'hikaru.codegen_missing', 'hikaru.crd', 'hikaru.generate', 'hikaru.meta', 'hikaru.naming', 'hikaru.tweaks', 'hikaru.utils', 'hikaru.version_kind', 'hikaru.watch']
IMPORT_CHECK = r"(?<![\w.])(?:hikaru)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HIKARU_HELP = [
    "# hikaru - مكتبة hikaru للغة APL",
]

_HIKARU_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hikaru_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HIKARU_CONSTS:
        return HIKARU_CONSTS[word]
    if word in HIKARU_FUNCS:
        return HIKARU_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HIKARU_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HIKARU_TOKEN.sub(_hikaru_replace, text)
