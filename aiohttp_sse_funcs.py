"""مولّد تلقائياً — مكتبة aiohttp_sse لـ APL.

مكتبة aiohttp_sse للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiohttp_sse، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOHTTP_SSE_FUNCS = {
    "يوهتب_س_س_ريسبونس": "aiohttp_sse.sse_response",
    "يوهتب_س_يفينت_ساورك_ريسبونس": "aiohttp_sse.EventSourceResponse",
    "يوهتب_س_يفينت_ساورك_ريسبونس_إيقاف_ستريمينج": "aiohttp_sse.EventSourceResponse.stop_streaming",
    "يوهتب_س_يفينت_ساورك_ريسبونس_اكتب_يوف": "aiohttp_sse.EventSourceResponse.write_eof",
    "يوهتب_س_يفينت_ساورك_ريسبونس_انتظار": "aiohttp_sse.EventSourceResponse.wait",
    "يوهتب_س_يفينت_ساورك_ريسبونس_بريبار": "aiohttp_sse.EventSourceResponse.prepare",
    "يوهتب_س_يفينت_ساورك_ريسبونس_سيند": "aiohttp_sse.EventSourceResponse.send",
    "يوهتب_س_يفينت_ساورك_ريسبونس_هل_كونيكتيد": "aiohttp_sse.EventSourceResponse.is_connected",
    "يوهتب_س_يفينت_ساورك_ريسبونس_ينابل_كومبريسيون": "aiohttp_sse.EventSourceResponse.enable_compression",
}

AIOHTTP_SSE_CONSTS = {
    "يوهتب_س_يفينت_ساورك_ريسبونس_افتراضي_LAST_EVENT_هيدير": "aiohttp_sse.EventSourceResponse.DEFAULT_LAST_EVENT_HEADER",
    "يوهتب_س_يفينت_ساورك_ريسبونس_افتراضي_PING_ينتيرفال": "aiohttp_sse.EventSourceResponse.DEFAULT_PING_INTERVAL",
    "يوهتب_س_يفينت_ساورك_ريسبونس_افتراضي_SEND_مهلة": "aiohttp_sse.EventSourceResponse.DEFAULT_SEND_TIMEOUT",
    "يوهتب_س_يفينت_ساورك_ريسبونس_افتراضي_سيباراتور": "aiohttp_sse.EventSourceResponse.DEFAULT_SEPARATOR",
}

IMPORT_MODULES = ['aiohttp_sse']
IMPORT_CHECK = r"(?<![\w.])(?:aiohttp_sse)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOHTTP_SSE_HELP = [
    "# aiohttp_sse - مكتبة aiohttp_sse للغة APL",
]

_AIOHTTP_SSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiohttp_sse_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOHTTP_SSE_CONSTS:
        return AIOHTTP_SSE_CONSTS[word]
    if word in AIOHTTP_SSE_FUNCS:
        return AIOHTTP_SSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOHTTP_SSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOHTTP_SSE_TOKEN.sub(_aiohttp_sse_replace, text)
