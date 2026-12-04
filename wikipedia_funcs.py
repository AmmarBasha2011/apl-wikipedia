"""مولّد تلقائياً — مكتبة wikipedia لـ APL.

مكتبة wikipedia للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wikipedia، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WIKIPEDIA_FUNCS = {
    "ويكيبيديا_وتيل_ديبوج": "wikipedia.util.debug",
    "ويكيبيديا_وتيل_ذاكرة_مؤقتة": "wikipedia.util.cache",
    "ويكيبيديا_وتيل_ذاكرة_مؤقتة_امسح_ذاكرة_مؤقتة": "wikipedia.util.cache.clear_cache",
    "ويكيبيديا_وتيل_ستداوت_ينكود": "wikipedia.util.stdout_encode",
    "ويكيبيديا_ويكيبيديا_باج": "wikipedia.wikipedia.page",
    "ويكيبيديا_ويكيبيديا_دونات": "wikipedia.wikipedia.donate",
    "ويكيبيديا_ويكيبيديا_ضبط_لانج": "wikipedia.wikipedia.set_lang",
    "ويكيبيديا_ويكيبيديا_ضبط_معدل_ليميتينج": "wikipedia.wikipedia.set_rate_limiting",
    "ويكيبيديا_ويكيبيديا_ضبط_وسير_اجينت": "wikipedia.wikipedia.set_user_agent",
    "ويكيبيديا_ويكيبيديا_عشوائي": "wikipedia.wikipedia.random",
    "ويكيبيديا_ويكيبيديا_ويكيبيديا_باج": "wikipedia.wikipedia.WikipediaPage",
    "ويكيبيديا_ويكيبيديا_ويكيبيديا_باج_سيكتيون": "wikipedia.wikipedia.WikipediaPage.section",
    "ويكيبيديا_ويكيبيديا_ويكيبيديا_باج_هتمل": "wikipedia.wikipedia.WikipediaPage.html",
    "ويكيبيديا_يكسيبتيونس_HTTP_مهلة_خطأ": "wikipedia.exceptions.HTTPTimeoutError",
    "ويكيبيديا_يكسيبتيونس_باج_خطأ": "wikipedia.exceptions.PageError",
    "ويكيبيديا_يكسيبتيونس_ديسامبيجواتيون_خطأ": "wikipedia.exceptions.DisambiguationError",
    "ويكيبيديا_يكسيبتيونس_ريديريكت_خطأ": "wikipedia.exceptions.RedirectError",
    "ويكيبيديا_يكسيبتيونس_ويكيبيديا_استثناء": "wikipedia.exceptions.WikipediaException",
}

WIKIPEDIA_CONSTS = {
    "ويكيبيديا_API_URL": "wikipedia.API_URL",
    "ويكيبيديا_ODD_ERROR_ميساج": "wikipedia.ODD_ERROR_MESSAGE",
    "ويكيبيديا_RATE_LIMIT": "wikipedia.RATE_LIMIT",
    "ويكيبيديا_USER_AGENT": "wikipedia.USER_AGENT",
    "ويكيبيديا_ويكيبيديا_API_URL": "wikipedia.wikipedia.API_URL",
    "ويكيبيديا_ويكيبيديا_ODD_ERROR_ميساج": "wikipedia.wikipedia.ODD_ERROR_MESSAGE",
    "ويكيبيديا_ويكيبيديا_RATE_LIMIT": "wikipedia.wikipedia.RATE_LIMIT",
    "ويكيبيديا_ويكيبيديا_USER_AGENT": "wikipedia.wikipedia.USER_AGENT",
    "ويكيبيديا_يكسيبتيونس_ODD_ERROR_ميساج": "wikipedia.exceptions.ODD_ERROR_MESSAGE",
}

IMPORT_MODULES = ['wikipedia', 'wikipedia.exceptions', 'wikipedia.util', 'wikipedia.wikipedia']
IMPORT_CHECK = r"(?<![\w.])(?:wikipedia)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WIKIPEDIA_HELP = [
    "# wikipedia - مكتبة wikipedia للغة APL",
]

_WIKIPEDIA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wikipedia_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WIKIPEDIA_CONSTS:
        return WIKIPEDIA_CONSTS[word]
    if word in WIKIPEDIA_FUNCS:
        return WIKIPEDIA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WIKIPEDIA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WIKIPEDIA_TOKEN.sub(_wikipedia_replace, text)
