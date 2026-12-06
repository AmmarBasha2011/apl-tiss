"""مولّد تلقائياً — مكتبة tiss لـ APL.

مكتبة tiss للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tiss، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TISS_FUNCS = {
    "تيس_توس_تابليس": "tiss.tuss.tables",
    "تيس_توس_سيرتش": "tiss.tuss.search",
    "تيس_توس_لوكوب": "tiss.tuss.lookup",
    "تيس_توس_معلومات": "tiss.tuss.info",
    "تيس_دومينيو_تابليس": "tiss.dominio.tables",
    "تيس_دومينيو_سيرتش": "tiss.dominio.search",
    "تيس_دومينيو_لوكوب": "tiss.dominio.lookup",
    "تيس_دومينيو_معلومات": "tiss.dominio.info",
    "تيس_ريد_اتواليزادو_يم": "tiss.rede.atualizado_em",
    "تيس_ريد_ريد_ينديسبونيفيل": "tiss.rede.RedeIndisponivel",
    "تيس_ريد_ريسومو_دا_وبيرادورا": "tiss.rede.resumo_da_operadora",
    "تيس_ريد_فونت": "tiss.rede.fonte",
    "تيس_ريد_وبيرادوراس_دو_يستابيليسيمينتو": "tiss.rede.operadoras_do_estabelecimento",
    "تيس_ريد_يستابيليسيمينتوس_دا_وبيرادورا": "tiss.rede.estabelecimentos_da_operadora",
    "تيس_ريفيرينسيا_اتواليزادو_يم": "tiss.referencia.atualizado_em",
    "تيس_ريفيرينسيا_افيسو": "tiss.referencia.aviso",
    "تيس_ريفيرينسيا_ريفيرينسيا_ينديسبونيفيل": "tiss.referencia.ReferenciaIndisponivel",
    "تيس_ريفيرينسيا_سيميستريس": "tiss.referencia.semestres",
    "تيس_ريفيرينسيا_فالور": "tiss.referencia.valor",
    "تيس_ريفيرينسيا_فونت": "tiss.referencia.fonte",
    "تيس_سادت_كاتالوج": "tiss.sadt_catalog",
    "تيس_سادت_ميسينج": "tiss.sadt_missing",
    "تيس_ساندبوكس_ديمونستراتيفو": "tiss.sandbox.demonstrativo",
    "تيس_ساندبوكس_ريسبوندير_اوتوريزاكاو": "tiss.sandbox.responder_autorizacao",
    "تيس_ساندبوكس_ساندبوكس_خطأ": "tiss.sandbox.SandboxError",
    "تيس_ساندبوكس_ينفيار_لوت": "tiss.sandbox.enviar_lote",
    "تيس_وبيرادوراس_بور_يميل": "tiss.operadoras.por_email",
    "تيس_وبيرادوراس_بيرفيل": "tiss.operadoras.perfil",
    "تيس_وبيرادوراس_سيرتش": "tiss.operadoras.search",
    "تيس_وبيرادوراس_لوكوب": "tiss.operadoras.lookup",
    "تيس_وبيرادوراس_معلومات": "tiss.operadoras.info",
    "تيس_يكسامبليس_حمّل": "tiss.examples.load",
    "تيس_يكسامبليس_ناميس": "tiss.examples.names",
}

TISS_CONSTS = {
    "تيس_ساندبوكس_NS": "tiss.sandbox.NS",
}

IMPORT_MODULES = ['tiss', 'tiss.dominio', 'tiss.examples', 'tiss.operadoras', 'tiss.rede', 'tiss.referencia', 'tiss.sandbox', 'tiss.tuss']
IMPORT_CHECK = r"(?<![\w.])(?:tiss)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TISS_HELP = [
    "# tiss - مكتبة tiss للغة APL",
]

_TISS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tiss_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TISS_CONSTS:
        return TISS_CONSTS[word]
    if word in TISS_FUNCS:
        return TISS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TISS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TISS_TOKEN.sub(_tiss_replace, text)
