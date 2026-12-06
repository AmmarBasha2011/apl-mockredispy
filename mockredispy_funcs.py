"""مولّد تلقائياً — مكتبة mockredispy لـ APL.

مكتبة mockredis للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mockredis، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOCKREDISPY_FUNCS = {
    "موكريديس_بيبيلين_موك_ريديس_بيبيلين": "mockredis.pipeline.MockRedisPipeline",
    "موكريديس_بيبيلين_موك_ريديس_بيبيلين_مولتي": "mockredis.pipeline.MockRedisPipeline.multi",
    "موكريديس_بيبيلين_موك_ريديس_بيبيلين_واتش": "mockredis.pipeline.MockRedisPipeline.watch",
    "موكريديس_بيبيلين_موك_ريديس_بيبيلين_يكسيكوت": "mockredis.pipeline.MockRedisPipeline.execute",
    "موكريديس_سكريبت_سكريبت": "mockredis.script.Script",
    "موكريديس_قفل_موك_ريديس_قفل": "mockredis.lock.MockRedisLock",
    "موكريديس_قفل_موك_ريديس_قفل_اكوير": "mockredis.lock.MockRedisLock.acquire",
    "موكريديس_قفل_موك_ريديس_قفل_ريليس": "mockredis.lock.MockRedisLock.release",
    "موكريديس_كلوك_سيستيم_كلوك": "mockredis.clock.SystemClock",
    "موكريديس_كلوك_سيستيم_كلوك_نو": "mockredis.clock.SystemClock.now",
    "موكريديس_كلوك_كلوك": "mockredis.clock.Clock",
    "موكريديس_كلوك_كلوك_نو": "mockredis.clock.Clock.now",
    "موكريديس_كلينت_جلب_إجمالي_ميليسيكوندس": "mockredis.client.get_total_milliseconds",
    "موكريديس_كلينت_موك_ريديس": "mockredis.client.MockRedis",
    "موكريديس_كلينت_موك_ريديس_احذف": "mockredis.client.MockRedis.delete",
    "موكريديس_كلينت_موك_ريديس_استدعاء": "mockredis.client.MockRedis.call",
    "موكريديس_كلينت_موك_ريديس_انتهاء": "mockredis.client.MockRedis.expire",
    "موكريديس_كلينت_موك_ريديس_بتل": "mockredis.client.MockRedis.pttl",
    "موكريديس_كلينت_موك_ريديس_بربوب": "mockredis.client.MockRedis.brpop",
    "موكريديس_كلينت_موك_ريديس_بربوبلبوش": "mockredis.client.MockRedis.brpoplpush",
    "موكريديس_كلينت_موك_ريديس_بسيتيكس": "mockredis.client.MockRedis.psetex",
    "موكريديس_كلينت_موك_ريديس_بلبوب": "mockredis.client.MockRedis.blpop",
    "موكريديس_كلينت_موك_ريديس_بوبليش": "mockredis.client.MockRedis.publish",
    "موكريديس_كلينت_موك_ريديس_بيبيلين": "mockredis.client.MockRedis.pipeline",
    "موكريديس_كلينت_موك_ريديس_بيكسبير": "mockredis.client.MockRedis.pexpire",
    "موكريديس_كلينت_موك_ريديس_بينج": "mockredis.client.MockRedis.ping",
    "موكريديس_كلينت_موك_ريديس_ترانساكتيون": "mockredis.client.MockRedis.transaction",
    "موكريديس_كلينت_موك_ريديس_جلب": "mockredis.client.MockRedis.get",
    "موكريديس_كلينت_موك_ريديس_جيتبيت": "mockredis.client.MockRedis.getbit",
    "موكريديس_كلينت_موك_ريديس_جيتسيت": "mockredis.client.MockRedis.getset",
    "موكريديس_كلينت_موك_ريديس_دبسيز": "mockredis.client.MockRedis.dbsize",
    "موكريديس_كلينت_موك_ريديس_دو_انتهاء": "mockredis.client.MockRedis.do_expire",
    "موكريديس_كلينت_موك_ريديس_ديكر": "mockredis.client.MockRedis.decr",
    "موكريديس_كلينت_موك_ريديس_ديكربي": "mockredis.client.MockRedis.decrby",
    "موكريديس_كلينت_موك_ريديس_ربوب": "mockredis.client.MockRedis.rpop",
    "موكريديس_كلينت_موك_ريديس_ربوبلبوش": "mockredis.client.MockRedis.rpoplpush",
    "موكريديس_كلينت_موك_ريديس_ربوش": "mockredis.client.MockRedis.rpush",
    "موكريديس_كلينت_موك_ريديس_رتّب": "mockredis.client.MockRedis.sort",
    "موكريديس_كلينت_موك_ريديس_ريجيستير_سكريبت": "mockredis.client.MockRedis.register_script",
    "موكريديس_كلينت_موك_ريديس_رينام": "mockredis.client.MockRedis.rename",
    "موكريديس_كلينت_موك_ريديس_رينامينكس": "mockredis.client.MockRedis.renamenx",
    "موكريديس_كلينت_موك_ريديس_زاد": "mockredis.client.MockRedis.zadd",
    "موكريديس_كلينت_موك_ريديس_زرانج": "mockredis.client.MockRedis.zrange",
    "موكريديس_كلينت_موك_ريديس_زرانجيبيسكور": "mockredis.client.MockRedis.zrangebyscore",
    "موكريديس_كلينت_موك_ريديس_زرانك": "mockredis.client.MockRedis.zrank",
    "موكريديس_كلينت_موك_ريديس_زريفرانج": "mockredis.client.MockRedis.zrevrange",
    "موكريديس_كلينت_موك_ريديس_زريفرانجيبيسكور": "mockredis.client.MockRedis.zrevrangebyscore",
    "موكريديس_كلينت_موك_ريديس_زريفرانك": "mockredis.client.MockRedis.zrevrank",
    "موكريديس_كلينت_موك_ريديس_زريم": "mockredis.client.MockRedis.zrem",
    "موكريديس_كلينت_موك_ريديس_زريمرانجيبيرانك": "mockredis.client.MockRedis.zremrangebyrank",
    "موكريديس_كلينت_موك_ريديس_زريمرانجيبيسكور": "mockredis.client.MockRedis.zremrangebyscore",
    "موكريديس_كلينت_موك_ريديس_زسكان": "mockredis.client.MockRedis.zscan",
    "موكريديس_كلينت_موك_ريديس_زسكان_تكرار": "mockredis.client.MockRedis.zscan_iter",
    "موكريديس_كلينت_موك_ريديس_زسكور": "mockredis.client.MockRedis.zscore",
    "موكريديس_كلينت_موك_ريديس_زكارد": "mockredis.client.MockRedis.zcard",
    "موكريديس_كلينت_موك_ريديس_زكاونت": "mockredis.client.MockRedis.zcount",
    "موكريديس_كلينت_موك_ريديس_زونيونستور": "mockredis.client.MockRedis.zunionstore",
    "موكريديس_كلينت_موك_ريديس_زينتيرستور": "mockredis.client.MockRedis.zinterstore",
    "موكريديس_كلينت_موك_ريديس_زينكربي": "mockredis.client.MockRedis.zincrby",
    "موكريديس_كلينت_موك_ريديس_ساد": "mockredis.client.MockRedis.sadd",
    "موكريديس_كلينت_موك_ريديس_سبوب": "mockredis.client.MockRedis.spop",
    "موكريديس_كلينت_موك_ريديس_سديف": "mockredis.client.MockRedis.sdiff",
    "موكريديس_كلينت_موك_ريديس_سديفستور": "mockredis.client.MockRedis.sdiffstore",
    "موكريديس_كلينت_موك_ريديس_سراندميمبير": "mockredis.client.MockRedis.srandmember",
    "موكريديس_كلينت_موك_ريديس_سريم": "mockredis.client.MockRedis.srem",
    "موكريديس_كلينت_موك_ريديس_سكارد": "mockredis.client.MockRedis.scard",
    "موكريديس_كلينت_موك_ريديس_سكان": "mockredis.client.MockRedis.scan",
    "موكريديس_كلينت_موك_ريديس_سكان_2": "mockredis.client.MockRedis.sscan",
    "موكريديس_كلينت_موك_ريديس_سكان_تكرار": "mockredis.client.MockRedis.scan_iter",
    "موكريديس_كلينت_موك_ريديس_سكان_تكرار_2": "mockredis.client.MockRedis.sscan_iter",
    "موكريديس_كلينت_موك_ريديس_سكريبت_حمّل": "mockredis.client.MockRedis.script_load",
    "موكريديس_كلينت_موك_ريديس_سكريبت_فلوش": "mockredis.client.MockRedis.script_flush",
    "موكريديس_كلينت_موك_ريديس_سكريبت_كيل": "mockredis.client.MockRedis.script_kill",
    "موكريديس_كلينت_موك_ريديس_سكريبت_يكسيستس": "mockredis.client.MockRedis.script_exists",
    "موكريديس_كلينت_موك_ريديس_سموف": "mockredis.client.MockRedis.smove",
    "موكريديس_كلينت_موك_ريديس_سميمبيرس": "mockredis.client.MockRedis.smembers",
    "موكريديس_كلينت_موك_ريديس_سونيون": "mockredis.client.MockRedis.sunion",
    "موكريديس_كلينت_موك_ريديس_سونيونستور": "mockredis.client.MockRedis.sunionstore",
    "موكريديس_كلينت_موك_ريديس_سيتبيت": "mockredis.client.MockRedis.setbit",
    "موكريديس_كلينت_موك_ريديس_سيتنكس": "mockredis.client.MockRedis.setnx",
    "موكريديس_كلينت_موك_ريديس_سيتيكس": "mockredis.client.MockRedis.setex",
    "موكريديس_كلينت_موك_ريديس_سيسميمبير": "mockredis.client.MockRedis.sismember",
    "موكريديس_كلينت_موك_ريديس_سينتير": "mockredis.client.MockRedis.sinter",
    "موكريديس_كلينت_موك_ريديس_سينتيرستور": "mockredis.client.MockRedis.sinterstore",
    "موكريديس_كلينت_موك_ريديس_ضبط": "mockredis.client.MockRedis.set",
    "موكريديس_كلينت_موك_ريديس_فروم_ورل": "mockredis.client.MockRedis.from_url",
    "موكريديس_كلينت_موك_ريديس_فلوشدب": "mockredis.client.MockRedis.flushdb",
    "موكريديس_كلينت_موك_ريديس_قفل": "mockredis.client.MockRedis.lock",
    "موكريديس_كلينت_موك_ريديس_كلينت": "mockredis.client.mock_redis_client",
    "موكريديس_كلينت_موك_ريديس_لبوب": "mockredis.client.MockRedis.lpop",
    "موكريديس_كلينت_موك_ريديس_لبوش": "mockredis.client.MockRedis.lpush",
    "موكريديس_كلينت_موك_ريديس_لتريم": "mockredis.client.MockRedis.ltrim",
    "موكريديس_كلينت_موك_ريديس_لرانج": "mockredis.client.MockRedis.lrange",
    "موكريديس_كلينت_موك_ريديس_لريم": "mockredis.client.MockRedis.lrem",
    "موكريديس_كلينت_موك_ريديس_لسيت": "mockredis.client.MockRedis.lset",
    "موكريديس_كلينت_موك_ريديس_لين": "mockredis.client.MockRedis.llen",
    "موكريديس_كلينت_موك_ريديس_لينديكس": "mockredis.client.MockRedis.lindex",
    "موكريديس_كلينت_موك_ريديس_مجيت": "mockredis.client.MockRedis.mget",
    "موكريديس_كلينت_موك_ريديس_مدة_حياة": "mockredis.client.MockRedis.ttl",
    "موكريديس_كلينت_موك_ريديس_مسيت": "mockredis.client.MockRedis.mset",
    "موكريديس_كلينت_موك_ريديس_مسيتنكس": "mockredis.client.MockRedis.msetnx",
    "موكريديس_كلينت_موك_ريديس_مفاتيح": "mockredis.client.MockRedis.keys",
    "موكريديس_كلينت_موك_ريديس_مولتي": "mockredis.client.MockRedis.multi",
    "موكريديس_كلينت_موك_ريديس_نوع": "mockredis.client.MockRedis.type",
    "موكريديس_كلينت_موك_ريديس_هجيت": "mockredis.client.MockRedis.hget",
    "موكريديس_كلينت_موك_ريديس_هجيتال": "mockredis.client.MockRedis.hgetall",
    "موكريديس_كلينت_موك_ريديس_هديل": "mockredis.client.MockRedis.hdel",
    "موكريديس_كلينت_موك_ريديس_هسكان": "mockredis.client.MockRedis.hscan",
    "موكريديس_كلينت_موك_ريديس_هسكان_تكرار": "mockredis.client.MockRedis.hscan_iter",
    "موكريديس_كلينت_موك_ريديس_هسيت": "mockredis.client.MockRedis.hset",
    "موكريديس_كلينت_موك_ريديس_هسيتنكس": "mockredis.client.MockRedis.hsetnx",
    "موكريديس_كلينت_موك_ريديس_هفالس": "mockredis.client.MockRedis.hvals",
    "موكريديس_كلينت_موك_ريديس_هكيس": "mockredis.client.MockRedis.hkeys",
    "موكريديس_كلينت_موك_ريديس_هلين": "mockredis.client.MockRedis.hlen",
    "موكريديس_كلينت_موك_ريديس_همجيت": "mockredis.client.MockRedis.hmget",
    "موكريديس_كلينت_موك_ريديس_همسيت": "mockredis.client.MockRedis.hmset",
    "موكريديس_كلينت_موك_ريديس_هيكسيستس": "mockredis.client.MockRedis.hexists",
    "موكريديس_كلينت_موك_ريديس_هينكربي": "mockredis.client.MockRedis.hincrby",
    "موكريديس_كلينت_موك_ريديس_هينكربيفلوت": "mockredis.client.MockRedis.hincrbyfloat",
    "موكريديس_كلينت_موك_ريديس_واتش": "mockredis.client.MockRedis.watch",
    "موكريديس_كلينت_موك_ريديس_ونواتش": "mockredis.client.MockRedis.unwatch",
    "موكريديس_كلينت_موك_ريديس_يتشو": "mockredis.client.MockRedis.echo",
    "موكريديس_كلينت_موك_ريديس_يفال": "mockredis.client.MockRedis.eval",
    "موكريديس_كلينت_موك_ريديس_يفالشا": "mockredis.client.MockRedis.evalsha",
    "موكريديس_كلينت_موك_ريديس_يكسبيريت": "mockredis.client.MockRedis.expireat",
    "موكريديس_كلينت_موك_ريديس_يكسيستس": "mockredis.client.MockRedis.exists",
    "موكريديس_كلينت_موك_ريديس_يكسيكوت": "mockredis.client.MockRedis.execute",
    "موكريديس_كلينت_موك_ريديس_ينكر": "mockredis.client.MockRedis.incr",
    "موكريديس_كلينت_موك_ريديس_ينكربي": "mockredis.client.MockRedis.incrby",
    "موكريديس_كلينت_موك_صارم_ريديس_كلينت": "mockredis.client.mock_strict_redis_client",
    "موكريديس_مجموعة_مرتبة_مجموعة_مرتبة": "mockredis.sortedset.SortedSet",
    "موكريديس_مجموعة_مرتبة_مجموعة_مرتبة_أدرج": "mockredis.sortedset.SortedSet.insert",
    "موكريديس_مجموعة_مرتبة_مجموعة_مرتبة_أدنى_سكور": "mockredis.sortedset.SortedSet.min_score",
    "موكريديس_مجموعة_مرتبة_مجموعة_مرتبة_أقصى_سكور": "mockredis.sortedset.SortedSet.max_score",
    "موكريديس_مجموعة_مرتبة_مجموعة_مرتبة_احذف": "mockredis.sortedset.SortedSet.remove",
    "موكريديس_مجموعة_مرتبة_مجموعة_مرتبة_امسح": "mockredis.sortedset.SortedSet.clear",
    "موكريديس_مجموعة_مرتبة_مجموعة_مرتبة_رانك": "mockredis.sortedset.SortedSet.rank",
    "موكريديس_مجموعة_مرتبة_مجموعة_مرتبة_سكور": "mockredis.sortedset.SortedSet.score",
    "موكريديس_مجموعة_مرتبة_مجموعة_مرتبة_سكوريرانج": "mockredis.sortedset.SortedSet.scorerange",
    "موكريديس_مجموعة_مرتبة_مجموعة_مرتبة_مدى": "mockredis.sortedset.SortedSet.range",
    "موكريديس_نوسيبلوجين_ويث_ريديس": "mockredis.noseplugin.WithRedis",
    "موكريديس_نوسيبلوجين_ويث_ريديس_خيارات": "mockredis.noseplugin.WithRedis.options",
    "موكريديس_نوسيبلوجين_ويث_ريديس_كونفيجور": "mockredis.noseplugin.WithRedis.configure",
}

MOCKREDISPY_CONSTS = {
}

IMPORT_MODULES = ['mockredis', 'mockredis.client', 'mockredis.clock', 'mockredis.lock', 'mockredis.noseplugin', 'mockredis.pipeline', 'mockredis.script', 'mockredis.sortedset']
IMPORT_CHECK = r"(?<![\w.])(?:mockredis)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOCKREDISPY_HELP = [
    "# mockredispy - مكتبة mockredis للغة APL",
]

_MOCKREDISPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mockredispy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOCKREDISPY_CONSTS:
        return MOCKREDISPY_CONSTS[word]
    if word in MOCKREDISPY_FUNCS:
        return MOCKREDISPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOCKREDISPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOCKREDISPY_TOKEN.sub(_mockredispy_replace, text)
