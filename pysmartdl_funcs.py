"""مولّد تلقائياً — مكتبة pysmartdl لـ APL.

مكتبة pySmartDL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pySmartDL، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSMARTDL_FUNCS = {
    "بي_سمارت_DL_بي_سمارت_DL_بوست_ثريدبول_اكتيونس": "pySmartDL.pySmartDL.post_threadpool_actions",
    "بي_سمارت_DL_بي_سمارت_DL_سمارت_DL": "pySmartDL.pySmartDL.SmartDL",
    "بي_سمارت_DL_بي_سمارت_DL_سمارت_DL_أضف_باسيك_اوثينتيكاتيون": "pySmartDL.pySmartDL.SmartDL.add_basic_authentication",
    "بي_سمارت_DL_بي_سمارت_DL_سمارت_DL_أضف_هاش_فيريفيكاتيون": "pySmartDL.pySmartDL.SmartDL.add_hash_verification",
    "بي_سمارت_DL_بي_سمارت_DL_سمارت_DL_إعادة_محاولة": "pySmartDL.pySmartDL.SmartDL.retry",
    "بي_سمارت_DL_بي_سمارت_DL_سمارت_DL_إيقاف": "pySmartDL.pySmartDL.SmartDL.stop",
    "بي_سمارت_DL_بي_سمارت_DL_سمارت_DL_انتظار": "pySmartDL.pySmartDL.SmartDL.wait",
    "بي_سمارت_DL_بي_سمارت_DL_سمارت_DL_باوس": "pySmartDL.pySmartDL.SmartDL.pause",
    "بي_سمارت_DL_بي_سمارت_DL_سمارت_DL_بدء": "pySmartDL.pySmartDL.SmartDL.start",
    "بي_سمارت_DL_بي_سمارت_DL_سمارت_DL_تري_التالي_ميرور": "pySmartDL.pySmartDL.SmartDL.try_next_mirror",
    "بي_سمارت_DL_بي_سمارت_DL_سمارت_DL_جلب_بروجريس": "pySmartDL.pySmartDL.SmartDL.get_progress",
    "بي_سمارت_DL_بي_سمارت_DL_سمارت_DL_جلب_بروجريس_بار": "pySmartDL.pySmartDL.SmartDL.get_progress_bar",
    "بي_سمارت_DL_بي_سمارت_DL_سمارت_DL_جلب_بيانات": "pySmartDL.pySmartDL.SmartDL.get_data",
    "بي_سمارت_DL_بي_سمارت_DL_سمارت_DL_جلب_بيانات_هاش": "pySmartDL.pySmartDL.SmartDL.get_data_hash",
    "بي_سمارت_DL_بي_سمارت_DL_سمارت_DL_جلب_جسون": "pySmartDL.pySmartDL.SmartDL.get_json",
    "بي_سمارت_DL_بي_سمارت_DL_سمارت_DL_جلب_دل_حجم": "pySmartDL.pySmartDL.SmartDL.get_dl_size",
    "بي_سمارت_DL_بي_سمارت_DL_سمارت_DL_جلب_دل_وقت": "pySmartDL.pySmartDL.SmartDL.get_dl_time",
    "بي_سمارت_DL_بي_سمارت_DL_سمارت_DL_جلب_ديست": "pySmartDL.pySmartDL.SmartDL.get_dest",
    "بي_سمارت_DL_بي_سمارت_DL_سمارت_DL_جلب_سبيد": "pySmartDL.pySmartDL.SmartDL.get_speed",
    "بي_سمارت_DL_بي_سمارت_DL_سمارت_DL_جلب_ستاتوس": "pySmartDL.pySmartDL.SmartDL.get_status",
    "بي_سمارت_DL_بي_سمارت_DL_سمارت_DL_جلب_فينال_حجم_ملف": "pySmartDL.pySmartDL.SmartDL.get_final_filesize",
    "بي_سمارت_DL_بي_سمارت_DL_سمارت_DL_جلب_يتا": "pySmartDL.pySmartDL.SmartDL.get_eta",
    "بي_سمارت_DL_بي_سمارت_DL_سمارت_DL_جلب_يرورس": "pySmartDL.pySmartDL.SmartDL.get_errors",
    "بي_سمارت_DL_بي_سمارت_DL_سمارت_DL_حد_سبيد": "pySmartDL.pySmartDL.SmartDL.limit_speed",
    "بي_سمارت_DL_بي_سمارت_DL_سمارت_DL_ريسوم": "pySmartDL.pySmartDL.SmartDL.resume",
    "بي_سمارت_DL_بي_سمارت_DL_سمارت_DL_فيتش_هاش_سومس": "pySmartDL.pySmartDL.SmartDL.fetch_hash_sums",
    "بي_سمارت_DL_بي_سمارت_DL_سمارت_DL_هل_سوكسيسفول": "pySmartDL.pySmartDL.SmartDL.isSuccessful",
    "بي_سمارت_DL_بي_سمارت_DL_سمارت_DL_هل_فينيشيد": "pySmartDL.pySmartDL.SmartDL.isFinished",
    "بي_سمارت_DL_بي_سمارت_DL_سمارت_DL_ونباوس": "pySmartDL.pySmartDL.SmartDL.unpause",
    "بي_سمارت_DL_بي_سمارت_DL_كانسيليد_استثناء": "pySmartDL.pySmartDL.CanceledException",
    "بي_سمارت_DL_بي_سمارت_DL_هاش_فيليد_استثناء": "pySmartDL.pySmartDL.HashFailedException",
    "بي_سمارت_DL_دونلود_دونلود": "pySmartDL.download.download",
    "بي_سمارت_DL_كونترول_ثريد_كونترول_ثريد": "pySmartDL.control_thread.ControlThread",
    "بي_سمارت_DL_كونترول_ثريد_كونترول_ثريد_جلب_بروجريس": "pySmartDL.control_thread.ControlThread.get_progress",
    "بي_سمارت_DL_كونترول_ثريد_كونترول_ثريد_جلب_دل_حجم": "pySmartDL.control_thread.ControlThread.get_dl_size",
    "بي_سمارت_DL_كونترول_ثريد_كونترول_ثريد_جلب_دل_وقت": "pySmartDL.control_thread.ControlThread.get_dl_time",
    "بي_سمارت_DL_كونترول_ثريد_كونترول_ثريد_جلب_سبيد": "pySmartDL.control_thread.ControlThread.get_speed",
    "بي_سمارت_DL_كونترول_ثريد_كونترول_ثريد_جلب_فينال_حجم_ملف": "pySmartDL.control_thread.ControlThread.get_final_filesize",
    "بي_سمارت_DL_كونترول_ثريد_كونترول_ثريد_جلب_يتا": "pySmartDL.control_thread.ControlThread.get_eta",
    "بي_سمارت_DL_كونترول_ثريد_كونترول_ثريد_شغّل": "pySmartDL.control_thread.ControlThread.run",
    "بي_سمارت_DL_كونترول_ثريد_كونترول_ثريد_كالك_ETA": "pySmartDL.control_thread.ControlThread.calcETA",
    "بي_سمارت_DL_كونترول_ثريد_كونترول_ثريد_كالك_دونلود_سبيد": "pySmartDL.control_thread.ControlThread.calcDownloadSpeed",
    "بي_سمارت_DL_وتيلس_إنشاء_ديبوجينج_لوجير": "pySmartDL.utils.create_debugging_logger",
    "بي_سمارت_DL_وتيلس_بروجريس_بار": "pySmartDL.utils.progress_bar",
    "بي_سمارت_DL_وتيلس_جلب_حجم_ملف": "pySmartDL.utils.get_filesize",
    "بي_سمارت_DL_وتيلس_جلب_عشوائي_وسيراجينت": "pySmartDL.utils.get_random_useragent",
    "بي_سمارت_DL_وتيلس_جلب_ملف_هاش": "pySmartDL.utils.get_file_hash",
    "بي_سمارت_DL_وتيلس_دومي_لوجير": "pySmartDL.utils.DummyLogger",
    "بي_سمارت_DL_وتيلس_دومي_لوجير_دومي_فونك": "pySmartDL.utils.DummyLogger.dummy_func",
    "بي_سمارت_DL_وتيلس_سيزيوف_هومان": "pySmartDL.utils.sizeof_human",
    "بي_سمارت_DL_وتيلس_كالك_مقطع_حجم": "pySmartDL.utils.calc_chunk_size",
    "بي_سمارت_DL_وتيلس_كومبين_فيليس": "pySmartDL.utils.combine_files",
    "بي_سمارت_DL_وتيلس_ماناجيد_ثريد_بول_يكسيكوتور": "pySmartDL.utils.ManagedThreadPoolExecutor",
    "بي_سمارت_DL_وتيلس_ماناجيد_ثريد_بول_يكسيكوتور_جلب_استثناء": "pySmartDL.utils.ManagedThreadPoolExecutor.get_exception",
    "بي_سمارت_DL_وتيلس_ماناجيد_ثريد_بول_يكسيكوتور_جلب_يكسيبتيونس": "pySmartDL.utils.ManagedThreadPoolExecutor.get_exceptions",
    "بي_سمارت_DL_وتيلس_ماناجيد_ثريد_بول_يكسيكوتور_دون": "pySmartDL.utils.ManagedThreadPoolExecutor.done",
    "بي_سمارت_DL_وتيلس_ماناجيد_ثريد_بول_يكسيكوتور_سوبميت": "pySmartDL.utils.ManagedThreadPoolExecutor.submit",
    "بي_سمارت_DL_وتيلس_هل_HTTP_مدى_سوبورتيد": "pySmartDL.utils.is_HTTPRange_supported",
    "بي_سمارت_DL_وتيلس_ورل_فيكس": "pySmartDL.utils.url_fix",
    "بي_سمارت_DL_وتيلس_وقت_هومان": "pySmartDL.utils.time_human",
}

PYSMARTDL_CONSTS = {
    "بي_سمارت_DL_وتيلس_افتراضي_لوجير_كريتيد": "pySmartDL.utils.DEFAULT_LOGGER_CREATED",
}

IMPORT_MODULES = ['pySmartDL', 'pySmartDL.control_thread', 'pySmartDL.download', 'pySmartDL.pySmartDL', 'pySmartDL.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pySmartDL)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSMARTDL_HELP = [
    "# pysmartdl - مكتبة pySmartDL للغة APL",
]

_PYSMARTDL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pysmartdl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSMARTDL_CONSTS:
        return PYSMARTDL_CONSTS[word]
    if word in PYSMARTDL_FUNCS:
        return PYSMARTDL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSMARTDL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSMARTDL_TOKEN.sub(_pysmartdl_replace, text)
