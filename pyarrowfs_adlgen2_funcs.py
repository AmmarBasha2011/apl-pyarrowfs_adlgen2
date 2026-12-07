"""مولّد تلقائياً — مكتبة pyarrowfs_adlgen2 لـ APL.

مكتبة pyarrowfs_adlgen2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyarrowfs_adlgen2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYARROWFS_ADLGEN2_FUNCS = {
    "بياروفس_ادلجين_2_كور_اكاونت_هاندلير": "pyarrowfs_adlgen2.core.AccountHandler",
    "بياروفس_ادلجين_2_كور_اكاونت_هاندلير_إلى_فس": "pyarrowfs_adlgen2.core.AccountHandler.to_fs",
    "بياروفس_ادلجين_2_كور_اكاونت_هاندلير_إنشاء_دير": "pyarrowfs_adlgen2.core.AccountHandler.create_dir",
    "بياروفس_ادلجين_2_كور_اكاونت_هاندلير_إنشاء_ملف_سيستيم": "pyarrowfs_adlgen2.core.AccountHandler.create_file_system",
    "بياروفس_ادلجين_2_كور_اكاونت_هاندلير_احذف_دير": "pyarrowfs_adlgen2.core.AccountHandler.delete_dir",
    "بياروفس_ادلجين_2_كور_اكاونت_هاندلير_احذف_دير_كونتينتس": "pyarrowfs_adlgen2.core.AccountHandler.delete_dir_contents",
    "بياروفس_ادلجين_2_كور_اكاونت_هاندلير_احذف_روت_دير_كونتينتس": "pyarrowfs_adlgen2.core.AccountHandler.delete_root_dir_contents",
    "بياروفس_ادلجين_2_كور_اكاونت_هاندلير_احذف_ملف": "pyarrowfs_adlgen2.core.AccountHandler.delete_file",
    "بياروفس_ادلجين_2_كور_اكاونت_هاندلير_احذف_ملف_سيستيم": "pyarrowfs_adlgen2.core.AccountHandler.delete_file_system",
    "بياروفس_ادلجين_2_كور_اكاونت_هاندلير_افتح_ألحق_تدفق": "pyarrowfs_adlgen2.core.AccountHandler.open_append_stream",
    "بياروفس_ادلجين_2_كور_اكاونت_هاندلير_افتح_اوتبوت_تدفق": "pyarrowfs_adlgen2.core.AccountHandler.open_output_stream",
    "بياروفس_ادلجين_2_كور_اكاونت_هاندلير_افتح_ينبوت_تدفق": "pyarrowfs_adlgen2.core.AccountHandler.open_input_stream",
    "بياروفس_ادلجين_2_كور_اكاونت_هاندلير_افتح_ينبوت_ملف": "pyarrowfs_adlgen2.core.AccountHandler.open_input_file",
    "بياروفس_ادلجين_2_كور_اكاونت_هاندلير_انسخ_ملف": "pyarrowfs_adlgen2.core.AccountHandler.copy_file",
    "بياروفس_ادلجين_2_كور_اكاونت_هاندلير_جلب_ملف_معلومات": "pyarrowfs_adlgen2.core.AccountHandler.get_file_info",
    "بياروفس_ادلجين_2_كور_اكاونت_هاندلير_جلب_ملف_معلومات_سيليكتور": "pyarrowfs_adlgen2.core.AccountHandler.get_file_info_selector",
    "بياروفس_ادلجين_2_كور_اكاونت_هاندلير_جلب_نوع_اسم": "pyarrowfs_adlgen2.core.AccountHandler.get_type_name",
    "بياروفس_ادلجين_2_كور_اكاونت_هاندلير_فروم_اكاونت_اسم": "pyarrowfs_adlgen2.core.AccountHandler.from_account_name",
    "بياروفس_ادلجين_2_كور_اكاونت_هاندلير_قائمة_ملف_سيستيمس": "pyarrowfs_adlgen2.core.AccountHandler.list_file_systems",
    "بياروفس_ادلجين_2_كور_اكاونت_هاندلير_موف": "pyarrowfs_adlgen2.core.AccountHandler.move",
    "بياروفس_ادلجين_2_كور_اكاونت_هاندلير_نورماليز_مسار": "pyarrowfs_adlgen2.core.AccountHandler.normalize_path",
    "بياروفس_ادلجين_2_كور_تيمياوتس": "pyarrowfs_adlgen2.core.Timeouts",
    "بياروفس_ادلجين_2_كور_داتالاك_جين_2_ملف": "pyarrowfs_adlgen2.core.DatalakeGen2File",
    "بياروفس_ادلجين_2_كور_داتالاك_جين_2_ملف_ألحق_بيانات": "pyarrowfs_adlgen2.core.DatalakeGen2File.append_data",
    "بياروفس_ادلجين_2_كور_داتالاك_جين_2_ملف_ابحث": "pyarrowfs_adlgen2.core.DatalakeGen2File.seek",
    "بياروفس_ادلجين_2_كور_داتالاك_جين_2_ملف_اقرأ": "pyarrowfs_adlgen2.core.DatalakeGen2File.read",
    "بياروفس_ادلجين_2_كور_داتالاك_جين_2_ملف_اكتب": "pyarrowfs_adlgen2.core.DatalakeGen2File.write",
    "بياروفس_ادلجين_2_كور_داتالاك_جين_2_ملف_تيل": "pyarrowfs_adlgen2.core.DatalakeGen2File.tell",
    "بياروفس_ادلجين_2_كور_داتالاك_جين_2_ملف_جلب_ملف_بروبيرتيس": "pyarrowfs_adlgen2.core.DatalakeGen2File.get_file_properties",
    "بياروفس_ادلجين_2_كور_داتالاك_جين_2_ملف_دونلود_ملف": "pyarrowfs_adlgen2.core.DatalakeGen2File.download_file",
    "بياروفس_ادلجين_2_كور_داتالاك_جين_2_ملف_فلوش": "pyarrowfs_adlgen2.core.DatalakeGen2File.flush",
    "بياروفس_ادلجين_2_كور_داتالاك_جين_2_ملف_فلوش_بيانات": "pyarrowfs_adlgen2.core.DatalakeGen2File.flush_data",
    "بياروفس_ادلجين_2_كور_داتالاك_جين_2_ملف_وريتيبل": "pyarrowfs_adlgen2.core.DatalakeGen2File.writeable",
    "بياروفس_ادلجين_2_كور_دوكومينت_مهلة": "pyarrowfs_adlgen2.core.document_timeout",
    "بياروفس_ادلجين_2_كور_فيليسيستيم_هاندلير": "pyarrowfs_adlgen2.core.FilesystemHandler",
    "بياروفس_ادلجين_2_كور_فيليسيستيم_هاندلير_إلى_فس": "pyarrowfs_adlgen2.core.FilesystemHandler.to_fs",
    "بياروفس_ادلجين_2_كور_فيليسيستيم_هاندلير_إنشاء_دير": "pyarrowfs_adlgen2.core.FilesystemHandler.create_dir",
    "بياروفس_ادلجين_2_كور_فيليسيستيم_هاندلير_إنشاء_ديريكتوري": "pyarrowfs_adlgen2.core.FilesystemHandler.create_directory",
    "بياروفس_ادلجين_2_كور_فيليسيستيم_هاندلير_احذف_دير": "pyarrowfs_adlgen2.core.FilesystemHandler.delete_dir",
    "بياروفس_ادلجين_2_كور_فيليسيستيم_هاندلير_احذف_دير_كونتينتس": "pyarrowfs_adlgen2.core.FilesystemHandler.delete_dir_contents",
    "بياروفس_ادلجين_2_كور_فيليسيستيم_هاندلير_احذف_ديريكتوري": "pyarrowfs_adlgen2.core.FilesystemHandler.delete_directory",
    "بياروفس_ادلجين_2_كور_فيليسيستيم_هاندلير_احذف_روت_دير_كونتينتس": "pyarrowfs_adlgen2.core.FilesystemHandler.delete_root_dir_contents",
    "بياروفس_ادلجين_2_كور_فيليسيستيم_هاندلير_احذف_ملف": "pyarrowfs_adlgen2.core.FilesystemHandler.delete_file",
    "بياروفس_ادلجين_2_كور_فيليسيستيم_هاندلير_احذف_ملف_2": "pyarrowfs_adlgen2.core.FilesystemHandler.delete_file_",
    "بياروفس_ادلجين_2_كور_فيليسيستيم_هاندلير_افتح_ألحق_تدفق": "pyarrowfs_adlgen2.core.FilesystemHandler.open_append_stream",
    "بياروفس_ادلجين_2_كور_فيليسيستيم_هاندلير_افتح_اوتبوت_تدفق": "pyarrowfs_adlgen2.core.FilesystemHandler.open_output_stream",
    "بياروفس_ادلجين_2_كور_فيليسيستيم_هاندلير_افتح_ينبوت_تدفق": "pyarrowfs_adlgen2.core.FilesystemHandler.open_input_stream",
    "بياروفس_ادلجين_2_كور_فيليسيستيم_هاندلير_افتح_ينبوت_ملف": "pyarrowfs_adlgen2.core.FilesystemHandler.open_input_file",
    "بياروفس_ادلجين_2_كور_فيليسيستيم_هاندلير_انسخ_ملف": "pyarrowfs_adlgen2.core.FilesystemHandler.copy_file",
    "بياروفس_ادلجين_2_كور_فيليسيستيم_هاندلير_جلب_باثس": "pyarrowfs_adlgen2.core.FilesystemHandler.get_paths",
    "بياروفس_ادلجين_2_كور_فيليسيستيم_هاندلير_جلب_ملف_معلومات": "pyarrowfs_adlgen2.core.FilesystemHandler.get_file_info",
    "بياروفس_ادلجين_2_كور_فيليسيستيم_هاندلير_جلب_ملف_معلومات_سيليكتور": "pyarrowfs_adlgen2.core.FilesystemHandler.get_file_info_selector",
    "بياروفس_ادلجين_2_كور_فيليسيستيم_هاندلير_جلب_نوع_اسم": "pyarrowfs_adlgen2.core.FilesystemHandler.get_type_name",
    "بياروفس_ادلجين_2_كور_فيليسيستيم_هاندلير_رينام_ديريكتوري": "pyarrowfs_adlgen2.core.FilesystemHandler.rename_directory",
    "بياروفس_ادلجين_2_كور_فيليسيستيم_هاندلير_رينام_ملف": "pyarrowfs_adlgen2.core.FilesystemHandler.rename_file",
    "بياروفس_ادلجين_2_كور_فيليسيستيم_هاندلير_فروم_اكاونت_اسم": "pyarrowfs_adlgen2.core.FilesystemHandler.from_account_name",
    "بياروفس_ادلجين_2_كور_فيليسيستيم_هاندلير_موف": "pyarrowfs_adlgen2.core.FilesystemHandler.move",
    "بياروفس_ادلجين_2_كور_فيليسيستيم_هاندلير_نورماليز_مسار": "pyarrowfs_adlgen2.core.FilesystemHandler.normalize_path",
}

PYARROWFS_ADLGEN2_CONSTS = {
    "بياروفس_ادلجين_2_كور_داتالاك_جين_2_ملف_افتراضي_BLOCK_SIZE": "pyarrowfs_adlgen2.core.DatalakeGen2File.DEFAULT_BLOCK_SIZE",
}

IMPORT_MODULES = ['pyarrowfs_adlgen2', 'pyarrowfs_adlgen2.core']
IMPORT_CHECK = r"(?<![\w.])(?:pyarrowfs_adlgen2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYARROWFS_ADLGEN2_HELP = [
    "# pyarrowfs_adlgen2 - مكتبة pyarrowfs_adlgen2 للغة APL",
]

_PYARROWFS_ADLGEN2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyarrowfs_adlgen2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYARROWFS_ADLGEN2_CONSTS:
        return PYARROWFS_ADLGEN2_CONSTS[word]
    if word in PYARROWFS_ADLGEN2_FUNCS:
        return PYARROWFS_ADLGEN2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYARROWFS_ADLGEN2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYARROWFS_ADLGEN2_TOKEN.sub(_pyarrowfs_adlgen2_replace, text)
