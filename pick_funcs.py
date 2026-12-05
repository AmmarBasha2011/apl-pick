"""مولّد تلقائياً — مكتبة pick لـ APL.

مكتبة pick للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pick، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PICK_FUNCS = {
    "بيك_باكيند_باكيند": "pick.backend.Backend",
    "بيك_باكيند_باكيند_ادنستر": "pick.backend.Backend.addnstr",
    "بيك_باكيند_باكيند_امسح": "pick.backend.Backend.clear",
    "بيك_باكيند_باكيند_تيردون": "pick.backend.Backend.teardown",
    "بيك_باكيند_باكيند_جيتش": "pick.backend.Backend.getch",
    "بيك_باكيند_باكيند_جيتماكسيكس": "pick.backend.Backend.getmaxyx",
    "بيك_باكيند_باكيند_ريفريش": "pick.backend.Backend.refresh",
    "بيك_باكيند_باكيند_سيتوب": "pick.backend.Backend.setup",
    "بيك_بليسيد_باكيند_بليسيد_باكيند": "pick.blessed_backend.BlessedBackend",
    "بيك_بليسيد_باكيند_بليسيد_باكيند_ادنستر": "pick.blessed_backend.BlessedBackend.addnstr",
    "بيك_بليسيد_باكيند_بليسيد_باكيند_امسح": "pick.blessed_backend.BlessedBackend.clear",
    "بيك_بليسيد_باكيند_بليسيد_باكيند_تيردون": "pick.blessed_backend.BlessedBackend.teardown",
    "بيك_بليسيد_باكيند_بليسيد_باكيند_جيتش": "pick.blessed_backend.BlessedBackend.getch",
    "بيك_بليسيد_باكيند_بليسيد_باكيند_جيتماكسيكس": "pick.blessed_backend.BlessedBackend.getmaxyx",
    "بيك_بليسيد_باكيند_بليسيد_باكيند_ريفريش": "pick.blessed_backend.BlessedBackend.refresh",
    "بيك_بليسيد_باكيند_بليسيد_باكيند_سيتوب": "pick.blessed_backend.BlessedBackend.setup",
    "بيك_بوسيتيون": "pick.Position",
    "بيك_بيك": "pick.pick",
    "بيك_بيكير": "pick.Picker",
    "بيك_بيكير_إعداد_كورسيس": "pick.Picker.config_curses",
    "بيك_بيكير_بدء": "pick.Picker.start",
    "بيك_بيكير_جلب_أسطر": "pick.Picker.get_lines",
    "بيك_بيكير_جلب_تيتل_أسطر": "pick.Picker.get_title_lines",
    "بيك_بيكير_جلب_خيار_أسطر": "pick.Picker.get_option_lines",
    "بيك_بيكير_جلب_سيليكتيد": "pick.Picker.get_selected",
    "بيك_بيكير_دراو": "pick.Picker.draw",
    "بيك_بيكير_شغّل_لوب": "pick.Picker.run_loop",
    "بيك_بيكير_مارك_فهرس": "pick.Picker.mark_index",
    "بيك_بيكير_موف_دون": "pick.Picker.move_down",
    "بيك_بيكير_موف_وب": "pick.Picker.move_up",
    "بيك_خيار": "pick.Option",
    "بيك_كورسيس_باكيند_كورسيس_باكيند": "pick.curses_backend.CursesBackend",
    "بيك_كورسيس_باكيند_كورسيس_باكيند_ادنستر": "pick.curses_backend.CursesBackend.addnstr",
    "بيك_كورسيس_باكيند_كورسيس_باكيند_امسح": "pick.curses_backend.CursesBackend.clear",
    "بيك_كورسيس_باكيند_كورسيس_باكيند_تيردون": "pick.curses_backend.CursesBackend.teardown",
    "بيك_كورسيس_باكيند_كورسيس_باكيند_جيتش": "pick.curses_backend.CursesBackend.getch",
    "بيك_كورسيس_باكيند_كورسيس_باكيند_جيتماكسيكس": "pick.curses_backend.CursesBackend.getmaxyx",
    "بيك_كورسيس_باكيند_كورسيس_باكيند_ريفريش": "pick.curses_backend.CursesBackend.refresh",
    "بيك_كورسيس_باكيند_كورسيس_باكيند_سيتوب": "pick.curses_backend.CursesBackend.setup",
}

PICK_CONSTS = {
    "بيك_سيمبول_سيركل_EMPTY": "pick.SYMBOL_CIRCLE_EMPTY",
    "بيك_سيمبول_سيركل_فيليد": "pick.SYMBOL_CIRCLE_FILLED",
}

IMPORT_MODULES = ['pick', 'pick.backend', 'pick.blessed_backend', 'pick.curses_backend']
IMPORT_CHECK = r"(?<![\w.])(?:pick)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PICK_HELP = [
    "# pick - مكتبة pick للغة APL",
]

_PICK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pick_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PICK_CONSTS:
        return PICK_CONSTS[word]
    if word in PICK_FUNCS:
        return PICK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PICK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PICK_TOKEN.sub(_pick_replace, text)
