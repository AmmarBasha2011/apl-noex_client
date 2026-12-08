# مكتبة noex_client للغة APL

مكتبة noex_client للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `noex_client`.

## التثبيت

```
عمار مكتبة تحميل noex_client
```

أو من داخل مشروعك:

```apl
استورد noex_client
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `noex_client`، فلازم تكون متسطبة:

```
pip install noex-client
```

## الكلمات اللي بتضيفها

**127 عنصراً عربياً** (الدوال: 125، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نويكس_كلينت_إعداد_اوث_خيارات` | `noex_client.config.AuthOptions` | دالة |
| `نويكس_كلينت_إعداد_ريكونيكت_خيارات` | `noex_client.config.ReconnectOptions` | دالة |
| `نويكس_كلينت_إعداد_كريدينتيال_خيارات` | `noex_client.config.CredentialOptions` | دالة |
| `نويكس_كلينت_إعداد_كلينت_خيارات` | `noex_client.config.ClientOptions` | دالة |
| `نويكس_كلينت_إعداد_ويلكوم_معلومات` | `noex_client.config.WelcomeInfo` | دالة |
| `نويكس_كلينت_ابي_اوث_اوث_API` | `noex_client.api.auth.AuthAPI` | دالة |
| `نويكس_كلينت_ابي_اوث_اوث_API_لوجاوت` | `noex_client.api.auth.AuthAPI.logout` | دالة |
| `نويكس_كلينت_ابي_اوث_اوث_API_لوجين` | `noex_client.api.auth.AuthAPI.login` | دالة |
| `نويكس_كلينت_ابي_اوث_اوث_API_وهومي` | `noex_client.api.auth.AuthAPI.whoami` | دالة |
| `نويكس_كلينت_ابي_اوديت_اوديت_API` | `noex_client.api.audit.AuditAPI` | دالة |
| `نويكس_كلينت_ابي_اوديت_اوديت_API_كويري` | `noex_client.api.audit.AuditAPI.query` | دالة |
| `نويكس_كلينت_ابي_بروسيدوريس_بروسيدوريس_API` | `noex_client.api.procedures.ProceduresAPI` | دالة |
| `نويكس_كلينت_ابي_بروسيدوريس_بروسيدوريس_API_استدعاء` | `noex_client.api.procedures.ProceduresAPI.call` | دالة |
| `نويكس_كلينت_ابي_بروسيدوريس_بروسيدوريس_API_جلب` | `noex_client.api.procedures.ProceduresAPI.get` | دالة |
| `نويكس_كلينت_ابي_بروسيدوريس_بروسيدوريس_API_حدّث` | `noex_client.api.procedures.ProceduresAPI.update` | دالة |
| `نويكس_كلينت_ابي_بروسيدوريس_بروسيدوريس_API_ريجيستير` | `noex_client.api.procedures.ProceduresAPI.register` | دالة |
| `نويكس_كلينت_ابي_بروسيدوريس_بروسيدوريس_API_قائمة` | `noex_client.api.procedures.ProceduresAPI.list` | دالة |
| `نويكس_كلينت_ابي_بروسيدوريس_بروسيدوريس_API_ونريجيستير` | `noex_client.api.procedures.ProceduresAPI.unregister` | دالة |
| `نويكس_كلينت_ابي_بوكيت_بوكيت_API` | `noex_client.api.bucket.BucketAPI` | دالة |
| `نويكس_كلينت_ابي_بوكيت_بوكيت_API_آخر` | `noex_client.api.bucket.BucketAPI.last` | دالة |
| `نويكس_كلينت_ابي_بوكيت_بوكيت_API_أدرج` | `noex_client.api.bucket.BucketAPI.insert` | دالة |
| `نويكس_كلينت_ابي_بوكيت_بوكيت_API_أدنى` | `noex_client.api.bucket.BucketAPI.min` | دالة |
| `نويكس_كلينت_ابي_بوكيت_بوكيت_API_أقصى` | `noex_client.api.bucket.BucketAPI.max` | دالة |
| `نويكس_كلينت_ابي_بوكيت_بوكيت_API_أول` | `noex_client.api.bucket.BucketAPI.first` | دالة |
| `نويكس_كلينت_ابي_بوكيت_بوكيت_API_احذف` | `noex_client.api.bucket.BucketAPI.delete` | دالة |
| `نويكس_كلينت_ابي_بوكيت_بوكيت_API_افج` | `noex_client.api.bucket.BucketAPI.avg` | دالة |
| `نويكس_كلينت_ابي_بوكيت_بوكيت_API_امسح` | `noex_client.api.bucket.BucketAPI.clear` | دالة |
| `نويكس_كلينت_ابي_بوكيت_بوكيت_API_باجينات` | `noex_client.api.bucket.BucketAPI.paginate` | دالة |
| `نويكس_كلينت_ابي_بوكيت_بوكيت_API_جد_واحد` | `noex_client.api.bucket.BucketAPI.find_one` | دالة |
| `نويكس_كلينت_ابي_بوكيت_بوكيت_API_جلب` | `noex_client.api.bucket.BucketAPI.get` | دالة |
| `نويكس_كلينت_ابي_بوكيت_بوكيت_API_حدّث` | `noex_client.api.bucket.BucketAPI.update` | دالة |
| `نويكس_كلينت_ابي_بوكيت_بوكيت_API_عدد` | `noex_client.api.bucket.BucketAPI.count` | دالة |
| `نويكس_كلينت_ابي_بوكيت_بوكيت_API_كل` | `noex_client.api.bucket.BucketAPI.all` | دالة |
| `نويكس_كلينت_ابي_بوكيت_بوكيت_API_مجموع` | `noex_client.api.bucket.BucketAPI.sum` | دالة |
| `نويكس_كلينت_ابي_بوكيت_بوكيت_API_وهير` | `noex_client.api.bucket.BucketAPI.where` | دالة |
| `نويكس_كلينت_ابي_روليس_روليس_API` | `noex_client.api.rules.RulesAPI` | دالة |
| `نويكس_كلينت_ابي_روليس_روليس_API_إحصاءات` | `noex_client.api.rules.RulesAPI.stats` | دالة |
| `نويكس_كلينت_ابي_روليس_روليس_API_احذف_فاكت` | `noex_client.api.rules.RulesAPI.delete_fact` | دالة |
| `نويكس_كلينت_ابي_روليس_روليس_API_جلب_رول` | `noex_client.api.rules.RulesAPI.get_rule` | دالة |
| `نويكس_كلينت_ابي_روليس_روليس_API_جلب_روليس` | `noex_client.api.rules.RulesAPI.get_rules` | دالة |
| `نويكس_كلينت_ابي_روليس_روليس_API_جلب_فاكت` | `noex_client.api.rules.RulesAPI.get_fact` | دالة |
| `نويكس_كلينت_ابي_روليس_روليس_API_جلب_كل_فاكتس` | `noex_client.api.rules.RulesAPI.get_all_facts` | دالة |
| `نويكس_كلينت_ابي_روليس_روليس_API_حدّث_رول` | `noex_client.api.rules.RulesAPI.update_rule` | دالة |
| `نويكس_كلينت_ابي_روليس_روليس_API_ديسابل_رول` | `noex_client.api.rules.RulesAPI.disable_rule` | دالة |
| `نويكس_كلينت_ابي_روليس_روليس_API_ريجيستير_رول` | `noex_client.api.rules.RulesAPI.register_rule` | دالة |
| `نويكس_كلينت_ابي_روليس_روليس_API_سوبسكريب` | `noex_client.api.rules.RulesAPI.subscribe` | دالة |
| `نويكس_كلينت_ابي_روليس_روليس_API_ضبط_فاكت` | `noex_client.api.rules.RulesAPI.set_fact` | دالة |
| `نويكس_كلينت_ابي_روليس_روليس_API_فاليدات_رول` | `noex_client.api.rules.RulesAPI.validate_rule` | دالة |
| `نويكس_كلينت_ابي_روليس_روليس_API_كويري_فاكتس` | `noex_client.api.rules.RulesAPI.query_facts` | دالة |
| `نويكس_كلينت_ابي_روليس_روليس_API_ونريجيستير_رول` | `noex_client.api.rules.RulesAPI.unregister_rule` | دالة |
| `نويكس_كلينت_ابي_روليس_روليس_API_ونسوبسكريب` | `noex_client.api.rules.RulesAPI.unsubscribe` | دالة |
| `نويكس_كلينت_ابي_روليس_روليس_API_يميت` | `noex_client.api.rules.RulesAPI.emit` | دالة |
| `نويكس_كلينت_ابي_روليس_روليس_API_ينابل_رول` | `noex_client.api.rules.RulesAPI.enable_rule` | دالة |
| `نويكس_كلينت_ابي_ستور_ستور_API` | `noex_client.api.store.StoreAPI` | دالة |
| `نويكس_كلينت_ابي_ستور_ستور_API_أسقط_بوكيت` | `noex_client.api.store.StoreAPI.drop_bucket` | دالة |
| `نويكس_كلينت_ابي_ستور_ستور_API_إحصاءات` | `noex_client.api.store.StoreAPI.stats` | دالة |
| `نويكس_كلينت_ابي_ستور_ستور_API_بوكيت` | `noex_client.api.store.StoreAPI.bucket` | دالة |
| `نويكس_كلينت_ابي_ستور_ستور_API_بوكيتس` | `noex_client.api.store.StoreAPI.buckets` | دالة |
| `نويكس_كلينت_ابي_ستور_ستور_API_ترانساكتيون` | `noex_client.api.store.StoreAPI.transaction` | دالة |
| `نويكس_كلينت_ابي_ستور_ستور_API_جلب_بوكيت_ستشيما` | `noex_client.api.store.StoreAPI.get_bucket_schema` | دالة |
| `نويكس_كلينت_ابي_ستور_ستور_API_حدّث_بوكيت` | `noex_client.api.store.StoreAPI.update_bucket` | دالة |
| `نويكس_كلينت_ابي_ستور_ستور_API_ديفين_بوكيت` | `noex_client.api.store.StoreAPI.define_bucket` | دالة |
| `نويكس_كلينت_ابي_ستور_ستور_API_ديفين_كويري` | `noex_client.api.store.StoreAPI.define_query` | دالة |
| `نويكس_كلينت_ابي_ستور_ستور_API_سوبسكريب` | `noex_client.api.store.StoreAPI.subscribe` | دالة |
| `نويكس_كلينت_ابي_ستور_ستور_API_قائمة_كويريس` | `noex_client.api.store.StoreAPI.list_queries` | دالة |
| `نويكس_كلينت_ابي_ستور_ستور_API_ونديفين_كويري` | `noex_client.api.store.StoreAPI.undefine_query` | دالة |
| `نويكس_كلينت_ابي_ستور_ستور_API_ونسوبسكريب` | `noex_client.api.store.StoreAPI.unsubscribe` | دالة |
| `نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API` | `noex_client.api.identity.IdentityAPI` | دالة |
| `نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_إنشاء_رول` | `noex_client.api.identity.IdentityAPI.create_role` | دالة |
| `نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_إنشاء_وسير` | `noex_client.api.identity.IdentityAPI.create_user` | دالة |
| `نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_احذف_رول` | `noex_client.api.identity.IdentityAPI.delete_role` | دالة |
| `نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_احذف_رول_2` | `noex_client.api.identity.IdentityAPI.remove_role` | دالة |
| `نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_احذف_وسير` | `noex_client.api.identity.IdentityAPI.delete_user` | دالة |
| `نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_اسيجن_رول` | `noex_client.api.identity.IdentityAPI.assign_role` | دالة |
| `نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_ترانسفير_ونير` | `noex_client.api.identity.IdentityAPI.transfer_owner` | دالة |
| `نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_تشانج_باسورد` | `noex_client.api.identity.IdentityAPI.change_password` | دالة |
| `نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_جرانت` | `noex_client.api.identity.IdentityAPI.grant` | دالة |
| `نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_جلب_اكل` | `noex_client.api.identity.IdentityAPI.get_acl` | دالة |
| `نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_جلب_وسير` | `noex_client.api.identity.IdentityAPI.get_user` | دالة |
| `نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_جلب_وسير_روليس` | `noex_client.api.identity.IdentityAPI.get_user_roles` | دالة |
| `نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_جلب_ونير` | `noex_client.api.identity.IdentityAPI.get_owner` | دالة |
| `نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_حدّث_رول` | `noex_client.api.identity.IdentityAPI.update_role` | دالة |
| `نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_حدّث_وسير` | `noex_client.api.identity.IdentityAPI.update_user` | دالة |
| `نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_ديسابل_وسير` | `noex_client.api.identity.IdentityAPI.disable_user` | دالة |
| `نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_ريسيت_باسورد` | `noex_client.api.identity.IdentityAPI.reset_password` | دالة |
| `نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_ريفريش_سيسيون` | `noex_client.api.identity.IdentityAPI.refresh_session` | دالة |
| `نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_ريفوك` | `noex_client.api.identity.IdentityAPI.revoke` | دالة |
| `نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_قائمة_روليس` | `noex_client.api.identity.IdentityAPI.list_roles` | دالة |
| `نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_قائمة_وسيرس` | `noex_client.api.identity.IdentityAPI.list_users` | دالة |
| `نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_لوجاوت` | `noex_client.api.identity.IdentityAPI.logout` | دالة |
| `نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_لوجين` | `noex_client.api.identity.IdentityAPI.login` | دالة |
| `نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_لوجين_ويث_سيكريت` | `noex_client.api.identity.IdentityAPI.login_with_secret` | دالة |
| `نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_مي_اكسيس` | `noex_client.api.identity.IdentityAPI.my_access` | دالة |
| `نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_وهومي` | `noex_client.api.identity.IdentityAPI.whoami` | دالة |
| `نويكس_كلينت_ابي_يدينتيتي_يدينتيتي_API_ينابل_وسير` | `noex_client.api.identity.IdentityAPI.enable_user` | دالة |
| `نويكس_كلينت_بروتوكول_بوش_راوتير_بوش_راوتير` | `noex_client.protocol.push_router.PushRouter` | دالة |
| `نويكس_كلينت_بروتوكول_بوش_راوتير_بوش_راوتير_هاندل_ميساج` | `noex_client.protocol.push_router.PushRouter.handle_message` | دالة |
| `نويكس_كلينت_بروتوكول_ريكويست_ماناجير_ريكويست_ماناجير` | `noex_client.protocol.request_manager.RequestManager` | دالة |
| `نويكس_كلينت_بروتوكول_ريكويست_ماناجير_ريكويست_ماناجير_ريجيكت_كل` | `noex_client.protocol.request_manager.RequestManager.reject_all` | دالة |
| `نويكس_كلينت_بروتوكول_ريكويست_ماناجير_ريكويست_ماناجير_سيند` | `noex_client.protocol.request_manager.RequestManager.send` | دالة |
| `نويكس_كلينت_بروتوكول_ريكويست_ماناجير_ريكويست_ماناجير_هاندل_ميساج` | `noex_client.protocol.request_manager.RequestManager.handle_message` | دالة |
| `نويكس_كلينت_ترانسبورت_ترانسبورت_ويب_سوكيت_ترانسبورت` | `noex_client.transport.transport.WebSocketTransport` | دالة |
| `نويكس_كلينت_ترانسبورت_ترانسبورت_ويب_سوكيت_ترانسبورت_ديسكونيكت` | `noex_client.transport.transport.WebSocketTransport.disconnect` | دالة |
| `نويكس_كلينت_ترانسبورت_ترانسبورت_ويب_سوكيت_ترانسبورت_سيند` | `noex_client.transport.transport.WebSocketTransport.send` | دالة |
| `نويكس_كلينت_ترانسبورت_ترانسبورت_ويب_سوكيت_ترانسبورت_سيند_اسينك` | `noex_client.transport.transport.WebSocketTransport.send_async` | دالة |
| `نويكس_كلينت_ترانسبورت_ترانسبورت_ويب_سوكيت_ترانسبورت_عند` | `noex_client.transport.transport.WebSocketTransport.on` | دالة |
| `نويكس_كلينت_ترانسبورت_ترانسبورت_ويب_سوكيت_ترانسبورت_كونيكت` | `noex_client.transport.transport.WebSocketTransport.connect` | دالة |
| `نويكس_كلينت_ترانسبورت_ريكونيكت_ريكونيكت_ستراتيجي` | `noex_client.transport.reconnect.ReconnectStrategy` | دالة |
| `نويكس_كلينت_ترانسبورت_ريكونيكت_ريكونيكت_ستراتيجي_جلب_تأخير` | `noex_client.transport.reconnect.ReconnectStrategy.get_delay` | دالة |
| `نويكس_كلينت_سوبسكريبتيون_سوبسكريبتيون_ماناجير_ريسوبسكريب_معلومات` | `noex_client.subscription.subscription_manager.ResubscribeInfo` | دالة |
| `نويكس_كلينت_سوبسكريبتيون_سوبسكريبتيون_ماناجير_سوبسكريبتيون_ماناجير` | `noex_client.subscription.subscription_manager.SubscriptionManager` | دالة |
| `نويكس_كلينت_سوبسكريبتيون_سوبسكريبتيون_ماناجير_سوبسكريبتيون_ماناجير_امسح` | `noex_client.subscription.subscription_manager.SubscriptionManager.clear` | دالة |
| `نويكس_كلينت_سوبسكريبتيون_سوبسكريبتيون_ماناجير_سوبسكريبتيون_ماناجير_ريجيستير` | `noex_client.subscription.subscription_manager.SubscriptionManager.register` | دالة |
| `نويكس_كلينت_سوبسكريبتيون_سوبسكريبتيون_ماناجير_سوبسكريبتيون_ماناجير_ريسوبسكريب_كل` | `noex_client.subscription.subscription_manager.SubscriptionManager.resubscribe_all` | دالة |
| `نويكس_كلينت_سوبسكريبتيون_سوبسكريبتيون_ماناجير_سوبسكريبتيون_ماناجير_هاندل_بوش` | `noex_client.subscription.subscription_manager.SubscriptionManager.handle_push` | دالة |
| `نويكس_كلينت_سوبسكريبتيون_سوبسكريبتيون_ماناجير_سوبسكريبتيون_ماناجير_ونريجيستير` | `noex_client.subscription.subscription_manager.SubscriptionManager.unregister` | دالة |
| `نويكس_كلينت_سوبسكريبتيون_سوبسكريبتيون_ماناجير_سوبسكريبتيون_ينتري` | `noex_client.subscription.subscription_manager.SubscriptionEntry` | دالة |
| `نويكس_كلينت_كلينت_نويكس_كلينت` | `noex_client.client.NoexClient` | دالة |
| `نويكس_كلينت_كلينت_نويكس_كلينت_ديسكونيكت` | `noex_client.client.NoexClient.disconnect` | دالة |
| `نويكس_كلينت_كلينت_نويكس_كلينت_ريكويست` | `noex_client.client.NoexClient.request` | دالة |
| `نويكس_كلينت_كلينت_نويكس_كلينت_عند` | `noex_client.client.NoexClient.on` | دالة |
| `نويكس_كلينت_كلينت_نويكس_كلينت_كونيكت` | `noex_client.client.NoexClient.connect` | دالة |
| `نويكس_كلينت_يرورس_ديسكونيكتيد_خطأ` | `noex_client.errors.DisconnectedError` | دالة |
| `نويكس_كلينت_يرورس_ريكويست_مهلة_خطأ` | `noex_client.errors.RequestTimeoutError` | دالة |
| `نويكس_كلينت_يرورس_نويكس_كلينت_خطأ` | `noex_client.errors.NoexClientError` | دالة |
| `نويكس_كلينت_إعداد_افتراضي_ريكويست_مهلة_MS` | `noex_client.config.DEFAULT_REQUEST_TIMEOUT_MS` | ثابت |
| `نويكس_كلينت_إعداد_افتراضي_كونيكت_مهلة_MS` | `noex_client.config.DEFAULT_CONNECT_TIMEOUT_MS` | ثابت |
