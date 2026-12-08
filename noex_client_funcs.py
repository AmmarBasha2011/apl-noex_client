"""مولّد تلقائياً — مكتبة noex_client لـ APL.

مكتبة noex_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية noex_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NOEX_CLIENT_FUNCS = {
    "نويكس_كلينت_إعداد_اوث_خيارات": "noex_client.config.AuthOptions",
    "نويكس_كلينت_إعداد_ريكونيكت_خيارات": "noex_client.config.ReconnectOptions",
    "نويكس_كلينت_إعداد_كريدينتيال_خيارات": "noex_client.config.CredentialOptions",
    "نويكس_كلينت_إعداد_كلينت_خيارات": "noex_client.config.ClientOptions",
    "نويكس_كلينت_إعداد_ويلكوم_معلومات": "noex_client.config.WelcomeInfo",
    "نويكس_كلينت_ابي_اوث_اوث_API": "noex_client.api.auth.AuthAPI",
    "نويكس_كلينت_ابي_اوث_اوث_API_لوجاوت": "noex_client.api.auth.AuthAPI.logout",
    "نويكس_كلينت_ابي_اوث_اوث_API_لوجين": "noex_client.api.auth.AuthAPI.login",
    "نويكس_كلينت_ابي_اوث_اوث_API_وهومي": "noex_client.api.auth.AuthAPI.whoami",
    "نويكس_كلينت_ابي_اوديت_اوديت_API": "noex_client.api.audit.AuditAPI",
    "نويكس_كلينت_ابي_اوديت_اوديت_API_كويري": "noex_client.api.audit.AuditAPI.query",
    "نويكس_كلينت_ابي_بروسيدوريس_بروسيدوريس_API": "noex_client.api.procedures.ProceduresAPI",
    "نويكس_كلينت_ابي_بروسيدوريس_بروسيدوريس_API_استدعاء": "noex_client.api.procedures.ProceduresAPI.call",
    "نويكس_كلينت_ابي_بروسيدوريس_بروسيدوريس_API_جلب": "noex_client.api.procedures.ProceduresAPI.get",
    "نويكس_كلينت_ابي_بروسيدوريس_بروسيدوريس_API_حدّث": "noex_client.api.procedures.ProceduresAPI.update",
    "نويكس_كلينت_ابي_بروسيدوريس_بروسيدوريس_API_ريجيستير": "noex_client.api.procedures.ProceduresAPI.register",
    "نويكس_كلينت_ابي_بروسيدوريس_بروسيدوريس_API_قائمة": "noex_client.api.procedures.ProceduresAPI.list",
    "نويكس_كلينت_ابي_بروسيدوريس_بروسيدوريس_API_ونريجيستير": "noex_client.api.procedures.ProceduresAPI.unregister",
    "نويكس_كلينت_ابي_بوكيت_بوكيت_API": "noex_client.api.bucket.BucketAPI",
    "نويكس_كلينت_ابي_بوكيت_بوكيت_API_آخر": "noex_client.api.bucket.BucketAPI.last",
    "نويكس_كلينت_ابي_بوكيت_بوكيت_API_أدرج": "noex_client.api.bucket.BucketAPI.insert",
    "نويكس_كلينت_ابي_بوكيت_بوكيت_API_أدنى": "noex_client.api.bucket.BucketAPI.min",
    "نويكس_كلينت_ابي_بوكيت_بوكيت_API_أقصى": "noex_client.api.bucket.BucketAPI.max",
    "نويكس_كلينت_ابي_بوكيت_بوكيت_API_أول": "noex_client.api.bucket.BucketAPI.first",
    "نويكس_كلينت_ابي_بوكيت_بوكيت_API_احذف": "noex_client.api.bucket.BucketAPI.delete",
    "نويكس_كلينت_ابي_بوكيت_بوكيت_API_افج": "noex_client.api.bucket.BucketAPI.avg",
    "نويكس_كلينت_ابي_بوكيت_بوكيت_API_امسح": "noex_client.api.bucket.BucketAPI.clear",
    "نويكس_كلينت_ابي_بوكيت_بوكيت_API_باجينات": "noex_client.api.bucket.BucketAPI.paginate",
    "نويكس_كلينت_ابي_بوكيت_بوكيت_API_جد_واحد": "noex_client.api.bucket.BucketAPI.find_one",
    "نويكس_كلينت_ابي_بوكيت_بوكيت_API_جلب": "noex_client.api.bucket.BucketAPI.get",
    "نويكس_كلينت_ابي_بوكيت_بوكيت_API_حدّث": "noex_client.api.bucket.BucketAPI.update",
    "نويكس_كلينت_ابي_بوكيت_بوكيت_API_عدد": "noex_client.api.bucket.BucketAPI.count",
    "نويكس_كلينت_ابي_بوكيت_بوكيت_API_كل": "noex_client.api.bucket.BucketAPI.all",
    "نويكس_كلينت_ابي_بوكيت_بوكيت_API_مجموع": "noex_client.api.bucket.BucketAPI.sum",
    "نويكس_كلينت_ابي_بوكيت_بوكيت_API_وهير": "noex_client.api.bucket.BucketAPI.where",
    "نويكس_كلينت_ابي_روليس_روليس_API": "noex_client.api.rules.RulesAPI",
    "نويكس_كلينت_ابي_روليس_روليس_API_إحصاءات": "noex_client.api.rules.RulesAPI.stats",
    "نويكس_كلينت_ابي_روليس_روليس_API_احذف_فاكت": "noex_client.api.rules.RulesAPI.delete_fact",
    "نويكس_كلينت_ابي_روليس_روليس_API_جلب_رول": "noex_client.api.rules.RulesAPI.get_rule",
    "نويكس_كلينت_ابي_روليس_روليس_API_جلب_روليس": "noex_client.api.rules.RulesAPI.get_rules",
    "نويكس_كلينت_ابي_روليس_روليس_API_جلب_فاكت": "noex_client.api.rules.RulesAPI.get_fact",
    "نويكس_كلينت_ابي_روليس_روليس_API_جلب_كل_فاكتس": "noex_client.api.rules.RulesAPI.get_all_facts",
    "نويكس_كلينت_ابي_روليس_روليس_API_حدّث_رول": "noex_client.api.rules.RulesAPI.update_rule",
    "نويكس_كلينت_ابي_روليس_روليس_API_ديسابل_رول": "noex_client.api.rules.RulesAPI.disable_rule",
    "نويكس_كلينت_ابي_روليس_روليس_API_ريجيستير_رول": "noex_client.api.rules.RulesAPI.register_rule",
    "نويكس_كلينت_ابي_روليس_روليس_API_سوبسكريب": "noex_client.api.rules.RulesAPI.subscribe",
    "نويكس_كلينت_ابي_روليس_روليس_API_ضبط_فاكت": "noex_client.api.rules.RulesAPI.set_fact",
    "نويكس_كلينت_ابي_روليس_روليس_API_فاليدات_رول": "noex_client.api.rules.RulesAPI.validate_rule",
    "نويكس_كلينت_ابي_روليس_روليس_API_كويري_فاكتس": "noex_client.api.rules.RulesAPI.query_facts",
    "نويكس_كلينت_ابي_روليس_روليس_API_ونريجيستير_رول": "noex_client.api.rules.RulesAPI.unregister_rule",
    "نويكس_كلينت_ابي_روليس_روليس_API_ونسوبسكريب": "noex_client.api.rules.RulesAPI.unsubscribe",
    "نويكس_كلينت_ابي_روليس_روليس_API_يميت": "noex_client.api.rules.RulesAPI.emit",
    "نويكس_كلينت_ابي_روليس_روليس_API_ينابل_رول": "noex_client.api.rules.RulesAPI.enable_rule",
    "نويكس_كلينت_ابي_ستور_ستور_API": "noex_client.api.store.StoreAPI",
    "نويكس_كلينت_ابي_ستور_ستور_API_أسقط_بوكيت": "noex_client.api.store.StoreAPI.drop_bucket",
    "نويكس_كلينت_ابي_ستور_ستور_API_إحصاءات": "noex_client.api.store.StoreAPI.stats",
    "نويكس_كلينت_ابي_ستور_ستور_API_بوكيت": "noex_client.api.store.StoreAPI.bucket",
    "نويكس_كلينت_ابي_ستور_ستور_API_بوكيتس": "noex_client.api.store.StoreAPI.buckets",
    "نويكس_كلينت_ابي_ستور_ستور_API_ترانساكتيون": "noex_client.api.store.StoreAPI.transaction",
    "نويكس_كلينت_ابي_ستور_ستور_API_جلب_بوكيت_ستشيما": "noex_client.api.store.StoreAPI.get_bucket_schema",
    "نويكس_كلينت_ابي_ستور_ستور_API_حدّث_بوكيت": "noex_client.api.store.StoreAPI.update_bucket",
    "نويكس_كلينت_ابي_ستور_ستور_API_ديفين_بوكيت": "noex_client.api.store.StoreAPI.define_bucket",
    "نويكس_كلينت_ابي_ستور_ستور_API_ديفين_كويري": "noex_client.api.store.StoreAPI.define_query",
    "نويكس_كلينت_ابي_ستور_ستور_API_سوبسكريب": "noex_client.api.store.StoreAPI.subscribe",
    "نويكس_كلينت_ابي_ستور_ستور_API_قائمة_كويريس": "noex_client.api.store.StoreAPI.list_queries",
    "نويكس_كلينت_ابي_ستور_ستور_API_ونديفين_كويري": "noex_client.api.store.StoreAPI.undefine_query",
    "نويكس_كلينت_ابي_ستور_ستور_API_ونسوبسكريب": "noex_client.api.store.StoreAPI.unsubscribe",
    "نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API": "noex_client.api.identity.IdentityAPI",
    "نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_إنشاء_رول": "noex_client.api.identity.IdentityAPI.create_role",
    "نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_إنشاء_وسير": "noex_client.api.identity.IdentityAPI.create_user",
    "نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_احذف_رول": "noex_client.api.identity.IdentityAPI.delete_role",
    "نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_احذف_رول_2": "noex_client.api.identity.IdentityAPI.remove_role",
    "نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_احذف_وسير": "noex_client.api.identity.IdentityAPI.delete_user",
    "نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_اسيجن_رول": "noex_client.api.identity.IdentityAPI.assign_role",
    "نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_ترانسفير_ونير": "noex_client.api.identity.IdentityAPI.transfer_owner",
    "نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_تشانج_باسورد": "noex_client.api.identity.IdentityAPI.change_password",
    "نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_جرانت": "noex_client.api.identity.IdentityAPI.grant",
    "نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_جلب_اكل": "noex_client.api.identity.IdentityAPI.get_acl",
    "نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_جلب_وسير": "noex_client.api.identity.IdentityAPI.get_user",
    "نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_جلب_وسير_روليس": "noex_client.api.identity.IdentityAPI.get_user_roles",
    "نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_جلب_ونير": "noex_client.api.identity.IdentityAPI.get_owner",
    "نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_حدّث_رول": "noex_client.api.identity.IdentityAPI.update_role",
    "نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_حدّث_وسير": "noex_client.api.identity.IdentityAPI.update_user",
    "نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_ديسابل_وسير": "noex_client.api.identity.IdentityAPI.disable_user",
    "نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_ريسيت_باسورد": "noex_client.api.identity.IdentityAPI.reset_password",
    "نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_ريفريش_سيسيون": "noex_client.api.identity.IdentityAPI.refresh_session",
    "نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_ريفوك": "noex_client.api.identity.IdentityAPI.revoke",
    "نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_قائمة_روليس": "noex_client.api.identity.IdentityAPI.list_roles",
    "نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_قائمة_وسيرس": "noex_client.api.identity.IdentityAPI.list_users",
    "نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_لوجاوت": "noex_client.api.identity.IdentityAPI.logout",
    "نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_لوجين": "noex_client.api.identity.IdentityAPI.login",
    "نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_لوجين_ويث_سيكريت": "noex_client.api.identity.IdentityAPI.login_with_secret",
    "نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_مي_اكسيس": "noex_client.api.identity.IdentityAPI.my_access",
    "نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_وهومي": "noex_client.api.identity.IdentityAPI.whoami",
    "نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_ينابل_وسير": "noex_client.api.identity.IdentityAPI.enable_user",
    "نويكس_كلينت_بروتوكول_بوش_راوتير_بوش_راوتير": "noex_client.protocol.push_router.PushRouter",
    "نويكس_كلينت_بروتوكول_بوش_راوتير_بوش_راوتير_هاندل_ميساج": "noex_client.protocol.push_router.PushRouter.handle_message",
    "نويكس_كلينت_بروتوكول_ريكويست_ماناجير_ريكويست_ماناجير": "noex_client.protocol.request_manager.RequestManager",
    "نويكس_كلينت_بروتوكول_ريكويست_ماناجير_ريكويست_ماناجير_ريجيكت_كل": "noex_client.protocol.request_manager.RequestManager.reject_all",
    "نويكس_كلينت_بروتوكول_ريكويست_ماناجير_ريكويست_ماناجير_سيند": "noex_client.protocol.request_manager.RequestManager.send",
    "نويكس_كلينت_بروتوكول_ريكويست_ماناجير_ريكويست_ماناجير_هاندل_ميساج": "noex_client.protocol.request_manager.RequestManager.handle_message",
    "نويكس_كلينت_ترانسبورت_ترانسبورت_ويب_سوكيت_ترانسبورت": "noex_client.transport.transport.WebSocketTransport",
    "نويكس_كلينت_ترانسبورت_ترانسبورت_ويب_سوكيت_ترانسبورت_ديسكونيكت": "noex_client.transport.transport.WebSocketTransport.disconnect",
    "نويكس_كلينت_ترانسبورت_ترانسبورت_ويب_سوكيت_ترانسبورت_سيند": "noex_client.transport.transport.WebSocketTransport.send",
    "نويكس_كلينت_ترانسبورت_ترانسبورت_ويب_سوكيت_ترانسبورت_سيند_اسينك": "noex_client.transport.transport.WebSocketTransport.send_async",
    "نويكس_كلينت_ترانسبورت_ترانسبورت_ويب_سوكيت_ترانسبورت_عند": "noex_client.transport.transport.WebSocketTransport.on",
    "نويكس_كلينت_ترانسبورت_ترانسبورت_ويب_سوكيت_ترانسبورت_كونيكت": "noex_client.transport.transport.WebSocketTransport.connect",
    "نويكس_كلينت_ترانسبورت_ريكونيكت_ريكونيكت_ستراتيجي": "noex_client.transport.reconnect.ReconnectStrategy",
    "نويكس_كلينت_ترانسبورت_ريكونيكت_ريكونيكت_ستراتيجي_جلب_تأخير": "noex_client.transport.reconnect.ReconnectStrategy.get_delay",
    "نويكس_كلينت_سوبسكريبتيون_سوبسكريبتيون_ماناجير_ريسوبسكريب_معلومات": "noex_client.subscription.subscription_manager.ResubscribeInfo",
    "نويكس_كلينت_سوبسكريبتيون_سوبسكريبتيون_ماناجير_سوبسكريبتيون_ماناجير": "noex_client.subscription.subscription_manager.SubscriptionManager",
    "نويكس_كلينت_سوبسكريبتيون_سوبسكريبتيون_ماناجير_سوبسكريبتيون_ماناجير_امسح": "noex_client.subscription.subscription_manager.SubscriptionManager.clear",
    "نويكس_كلينت_سوبسكريبتيون_سوبسكريبتيون_ماناجير_سوبسكريبتيون_ماناجير_ريجيستير": "noex_client.subscription.subscription_manager.SubscriptionManager.register",
    "نويكس_كلينت_سوبسكريبتيون_سوبسكريبتيون_ماناجير_سوبسكريبتيون_ماناجير_ريسوبسكريب_كل": "noex_client.subscription.subscription_manager.SubscriptionManager.resubscribe_all",
    "نويكس_كلينت_سوبسكريبتيون_سوبسكريبتيون_ماناجير_سوبسكريبتيون_ماناجير_هاندل_بوش": "noex_client.subscription.subscription_manager.SubscriptionManager.handle_push",
    "نويكس_كلينت_سوبسكريبتيون_سوبسكريبتيون_ماناجير_سوبسكريبتيون_ماناجير_ونريجيستير": "noex_client.subscription.subscription_manager.SubscriptionManager.unregister",
    "نويكس_كلينت_سوبسكريبتيون_سوبسكريبتيون_ماناجير_سوبسكريبتيون_ينتري": "noex_client.subscription.subscription_manager.SubscriptionEntry",
    "نويكس_كلينت_كلينت_نويكس_كلينت": "noex_client.client.NoexClient",
    "نويكس_كلينت_كلينت_نويكس_كلينت_ديسكونيكت": "noex_client.client.NoexClient.disconnect",
    "نويكس_كلينت_كلينت_نويكس_كلينت_ريكويست": "noex_client.client.NoexClient.request",
    "نويكس_كلينت_كلينت_نويكس_كلينت_عند": "noex_client.client.NoexClient.on",
    "نويكس_كلينت_كلينت_نويكس_كلينت_كونيكت": "noex_client.client.NoexClient.connect",
    "نويكس_كلينت_يرورس_ديسكونيكتيد_خطأ": "noex_client.errors.DisconnectedError",
    "نويكس_كلينت_يرورس_ريكويست_مهلة_خطأ": "noex_client.errors.RequestTimeoutError",
    "نويكس_كلينت_يرورس_نويكس_كلينت_خطأ": "noex_client.errors.NoexClientError",
}

NOEX_CLIENT_CONSTS = {
    "نويكس_كلينت_إعداد_افتراضي_ريكويست_مهلة_MS": "noex_client.config.DEFAULT_REQUEST_TIMEOUT_MS",
    "نويكس_كلينت_إعداد_افتراضي_كونيكت_مهلة_MS": "noex_client.config.DEFAULT_CONNECT_TIMEOUT_MS",
}

IMPORT_MODULES = ['noex_client', 'noex_client.api.audit', 'noex_client.api.auth', 'noex_client.api.bucket', 'noex_client.api.identity', 'noex_client.api.procedures', 'noex_client.api.rules', 'noex_client.api.store', 'noex_client.client', 'noex_client.config', 'noex_client.errors', 'noex_client.protocol.push_router', 'noex_client.protocol.request_manager', 'noex_client.subscription.subscription_manager', 'noex_client.transport.reconnect', 'noex_client.transport.transport']
IMPORT_CHECK = r"(?<![\w.])(?:noex_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NOEX_CLIENT_HELP = [
    "# noex_client - مكتبة noex_client للغة APL",
]

_NOEX_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _noex_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NOEX_CLIENT_CONSTS:
        return NOEX_CLIENT_CONSTS[word]
    if word in NOEX_CLIENT_FUNCS:
        return NOEX_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NOEX_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NOEX_CLIENT_TOKEN.sub(_noex_client_replace, text)
