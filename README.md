Last updated: 2026-12-08

# مكتبة featheros للغة APL

مكتبة feather للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `feather`.

## التثبيت

```
عمار مكتبة تحميل featheros
```

أو من داخل مشروعك:

```apl
استورد feather
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `feather`، فلازم تكون متسطبة:

```
pip install featheros
```

## الكلمات اللي بتضيفها

**201 عنصراً عربياً** (الدوال: 200، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فيثير_إعداد_إعداد_ستشيما` | `feather.config.ConfigSchema` | دالة |
| `فيثير_إعداد_إعداد_ماناجير` | `feather.config.ConfigManager` | دالة |
| `فيثير_إعداد_إعداد_ماناجير_جلب` | `feather.config.ConfigManager.get` | دالة |
| `فيثير_إعداد_إعداد_ماناجير_ساف` | `feather.config.ConfigManager.save` | دالة |
| `فيثير_إعداد_إعداد_ماناجير_ضبط` | `feather.config.ConfigManager.set` | دالة |
| `فيثير_إعداد_إعداد_ماناجير_فاليدات` | `feather.config.ConfigManager.validate` | دالة |
| `فيثير_اب_اب` | `feather.app.App` | دالة |
| `فيثير_اب_اب_ابي` | `feather.app.App.api` | دالة |
| `فيثير_اب_اب_باج` | `feather.app.App.page` | دالة |
| `فيثير_اب_اب_شغّل` | `feather.app.App.run` | دالة |
| `فيثير_اب_اب_وس_بلوجين` | `feather.app.App.use_plugin` | دالة |
| `فيثير_ابي_ديكوراتورس_ادمين_ريكويريد` | `feather.api.decorators.admin_required` | دالة |
| `فيثير_ابي_ديكوراتورس_اوث_ريكويريد` | `feather.api.decorators.auth_required` | دالة |
| `فيثير_ابي_ديكوراتورس_ذاكرة_مؤقتة` | `feather.api.decorators.cache` | دالة |
| `فيثير_ابي_ديكوراتورس_فاليدات_ستشيما` | `feather.api.decorators.validate_schema` | دالة |
| `فيثير_ابي_ديكوراتورس_معدل_حد` | `feather.api.decorators.rate_limit` | دالة |
| `فيثير_ابي_راوتيس_API_راوتير` | `feather.api.routes.APIRouter` | دالة |
| `فيثير_ابي_راوتيس_API_راوتير_جسون_ريسبونس` | `feather.api.routes.APIRouter.json_response` | دالة |
| `فيثير_ابي_راوتيس_API_راوتير_خطأ_ريسبونس` | `feather.api.routes.APIRouter.error_response` | دالة |
| `فيثير_ابي_راوتيس_API_راوتير_سوكسيس_ريسبونس` | `feather.api.routes.APIRouter.success_response` | دالة |
| `فيثير_ابي_راوتيس_ابي_هاندلير` | `feather.api.routes.api_handler` | دالة |
| `فيثير_ابي_راوتيس_احذف` | `feather.api.routes.delete` | دالة |
| `فيثير_ابي_راوتيس_بوت` | `feather.api.routes.put` | دالة |
| `فيثير_ابي_راوتيس_بوست` | `feather.api.routes.post` | دالة |
| `فيثير_ابي_راوتيس_جلب` | `feather.api.routes.get` | دالة |
| `فيثير_ابي_راوتيس_راوت` | `feather.api.routes.route` | دالة |
| `فيثير_ابي_راوتيس_فاليدات_ريكويست` | `feather.api.routes.validate_request` | دالة |
| `فيثير_اسينك_سوبورت_اسينك_اب` | `feather.async_support.AsyncApp` | دالة |
| `فيثير_اسينك_سوبورت_اسينك_اب_إنشاء_تاسك` | `feather.async_support.AsyncApp.create_task` | دالة |
| `فيثير_اسينك_سوبورت_اسينك_اب_جاثير` | `feather.async_support.AsyncApp.gather` | دالة |
| `فيثير_اسينك_سوبورت_اسينك_اب_شغّل_اسينك` | `feather.async_support.AsyncApp.run_async` | دالة |
| `فيثير_اسينك_سوبورت_باكجراوند_تاسك` | `feather.async_support.background_task` | دالة |
| `فيثير_اسينك_سوبورت_باكجراوند_تاسك_كويوي` | `feather.async_support.BackgroundTaskQueue` | دالة |
| `فيثير_اسينك_سوبورت_باكجراوند_تاسك_كويوي_إيقاف` | `feather.async_support.BackgroundTaskQueue.stop` | دالة |
| `فيثير_اسينك_سوبورت_باكجراوند_تاسك_كويوي_بدء` | `feather.async_support.BackgroundTaskQueue.start` | دالة |
| `فيثير_اسينك_سوبورت_باكجراوند_تاسك_كويوي_جلب_نتيجة` | `feather.async_support.BackgroundTaskQueue.get_result` | دالة |
| `فيثير_اسينك_سوبورت_باكجراوند_تاسك_كويوي_سوبميت` | `feather.async_support.BackgroundTaskQueue.submit` | دالة |
| `فيثير_اسينك_سوبورت_باكجراوند_تاسك_كويوي_هل_كومبليت` | `feather.async_support.BackgroundTaskQueue.is_complete` | دالة |
| `فيثير_برودوكتيون_اسيت_بيبيلين` | `feather.production.AssetPipeline` | دالة |
| `فيثير_برودوكتيون_اسيت_بيبيلين_بوندل_اسيتس` | `feather.production.AssetPipeline.bundle_assets` | دالة |
| `فيثير_برودوكتيون_اسيت_بيبيلين_جينيرات_ذاكرة_مؤقتة_مانيفيست` | `feather.production.AssetPipeline.generate_cache_manifest` | دالة |
| `فيثير_برودوكتيون_برودوكتيون_إعداد` | `feather.production.ProductionConfig` | دالة |
| `فيثير_برودوكتيون_برودوكتيون_إعداد_إنشاء_هيلث_تشيك_يندبوينت` | `feather.production.ProductionConfig.create_health_check_endpoint` | دالة |
| `فيثير_برودوكتيون_برودوكتيون_إعداد_جينيرات_جونيكورن_إعداد` | `feather.production.ProductionConfig.generate_gunicorn_config` | دالة |
| `فيثير_برودوكتيون_برودوكتيون_إعداد_جينيرات_نجينكس_إعداد` | `feather.production.ProductionConfig.generate_nginx_config` | دالة |
| `فيثير_برودوكتيون_برودوكتيون_إعداد_جينيرات_وفيكورن_إعداد` | `feather.production.ProductionConfig.generate_uvicorn_config` | دالة |
| `فيثير_بلوجينس_ريجيستري_بلوجين_ريجيستري` | `feather.plugins.registry.PluginRegistry` | دالة |
| `فيثير_بلوجينس_ريجيستري_بلوجين_ريجيستري_جلب` | `feather.plugins.registry.PluginRegistry.get` | دالة |
| `فيثير_بلوجينس_ريجيستري_بلوجين_ريجيستري_ريجيستير` | `feather.plugins.registry.PluginRegistry.register` | دالة |
| `فيثير_بلوجينس_ريجيستري_بلوجين_ريجيستري_قائمة_بلوجينس` | `feather.plugins.registry.PluginRegistry.list_plugins` | دالة |
| `فيثير_بلوجينس_ساندبوكس_بلوجين_فاليداتور` | `feather.plugins.sandbox.PluginValidator` | دالة |
| `فيثير_بلوجينس_ساندبوكس_بلوجين_فاليداتور_فاليدات_بلوجين` | `feather.plugins.sandbox.PluginValidator.validate_plugin` | دالة |
| `فيثير_بلوجينس_ساندبوكس_سوبروسيس_ساندبوكس` | `feather.plugins.sandbox.SubprocessSandbox` | دالة |
| `فيثير_بلوجينس_ساندبوكس_سوبروسيس_ساندبوكس_يكسيكوت_فونكتيون` | `feather.plugins.sandbox.SubprocessSandbox.execute_function` | دالة |
| `فيثير_بلوجينس_سيكوريتي_بلوجين_سيكوريتي` | `feather.plugins.security.PluginSecurity` | دالة |
| `فيثير_بلوجينس_سيكوريتي_بلوجين_سيكوريتي_تشيك_بيرميسيونس` | `feather.plugins.security.PluginSecurity.check_permissions` | دالة |
| `فيثير_بلوجينس_سيكوريتي_بلوجين_سيكوريتي_سيجن_بلوجين` | `feather.plugins.security.PluginSecurity.sign_plugin` | دالة |
| `فيثير_بلوجينس_سيكوريتي_بلوجين_سيكوريتي_فيريفي_بلوجين` | `feather.plugins.security.PluginSecurity.verify_plugin` | دالة |
| `فيثير_بلوجينس_سيكوريتي_ساندبوكس` | `feather.plugins.security.Sandbox` | دالة |
| `فيثير_بلوجينس_سيكوريتي_ساندبوكس_يكسيكوت` | `feather.plugins.security.Sandbox.execute` | دالة |
| `فيثير_بلوجينس_فيرسيونينج_ديبيندينسي_ريسولفير` | `feather.plugins.versioning.DependencyResolver` | دالة |
| `فيثير_بلوجينس_فيرسيونينج_ديبيندينسي_ريسولفير_تشيك_ديبيندينسيس` | `feather.plugins.versioning.DependencyResolver.check_dependencies` | دالة |
| `فيثير_بلوجينس_فيرسيونينج_ديبيندينسي_ريسولفير_ريجيستير_ينستاليد` | `feather.plugins.versioning.DependencyResolver.register_installed` | دالة |
| `فيثير_بلوجينس_فيرسيونينج_فيرسيون` | `feather.plugins.versioning.Version` | دالة |
| `فيثير_بلوجينس_فيرسيونينج_فيرسيون_بارس` | `feather.plugins.versioning.Version.parse` | دالة |
| `فيثير_بلوجينس_فيرسيونينج_فيرسيون_كونسترينت` | `feather.plugins.versioning.VersionConstraint` | دالة |
| `فيثير_بلوجينس_فيرسيونينج_فيرسيون_كونسترينت_مطابقات` | `feather.plugins.versioning.VersionConstraint.matches` | دالة |
| `فيثير_بلوجينس_لودير_بلوجين_لودير` | `feather.plugins.loader.PluginLoader` | دالة |
| `فيثير_بلوجينس_لودير_بلوجين_لودير_حمّل_بلوجين` | `feather.plugins.loader.PluginLoader.load_plugin` | دالة |
| `فيثير_بلوجينس_لودير_بلوجين_لودير_ينستال_بلوجين` | `feather.plugins.loader.PluginLoader.install_plugin` | دالة |
| `فيثير_بلوجينس_ماركيتبلاك_بلوجين_ماركيتبلاك` | `feather.plugins.marketplace.PluginMarketplace` | دالة |
| `فيثير_بلوجينس_ماركيتبلاك_بلوجين_ماركيتبلاك_بوبليش_بلوجين` | `feather.plugins.marketplace.PluginMarketplace.publish_plugin` | دالة |
| `فيثير_بلوجينس_ماركيتبلاك_بلوجين_ماركيتبلاك_جلب_بلوجين_معلومات` | `feather.plugins.marketplace.PluginMarketplace.get_plugin_info` | دالة |
| `فيثير_بلوجينس_ماركيتبلاك_بلوجين_ماركيتبلاك_جلب_دونلود_ورل` | `feather.plugins.marketplace.PluginMarketplace.get_download_url` | دالة |
| `فيثير_بلوجينس_ماركيتبلاك_بلوجين_ماركيتبلاك_ديسبلي_سيرتش_ريسولتس` | `feather.plugins.marketplace.PluginMarketplace.display_search_results` | دالة |
| `فيثير_بلوجينس_ماركيتبلاك_بلوجين_ماركيتبلاك_سيرتش` | `feather.plugins.marketplace.PluginMarketplace.search` | دالة |
| `فيثير_بلوجينس_ماركيتبلاك_بلوجين_ماركيتبلاك_قائمة_فيتوريد` | `feather.plugins.marketplace.PluginMarketplace.list_featured` | دالة |
| `فيثير_بلوجينس_ماركيتبلاك_بلوجين_ماركيتبلاك_قائمة_كاتيجوريس` | `feather.plugins.marketplace.PluginMarketplace.list_categories` | دالة |
| `فيثير_بلوجينس_ماركيتبلاك_بلوجين_ماركيتبلاك_ينستال_ويث_فاليداتيون` | `feather.plugins.marketplace.PluginMarketplace.install_with_validation` | دالة |
| `فيثير_بلوجينس_يكسيكوتور_بلوجين_بيرميسيونس` | `feather.plugins.executor.PluginPermissions` | دالة |
| `فيثير_بلوجينس_يكسيكوتور_بلوجين_يكسيكوتور` | `feather.plugins.executor.PluginExecutor` | دالة |
| `فيثير_بلوجينس_يكسيكوتور_بلوجين_يكسيكوتور_تشيك_بيرميسيون` | `feather.plugins.executor.PluginExecutor.check_permission` | دالة |
| `فيثير_بلوجينس_يكسيكوتور_بلوجين_يكسيكوتور_حمّل_بلوجين` | `feather.plugins.executor.PluginExecutor.load_plugin` | دالة |
| `فيثير_بلوجينس_يكسيكوتور_بلوجين_يكسيكوتور_ونلود_بلوجين` | `feather.plugins.executor.PluginExecutor.unload_plugin` | دالة |
| `فيثير_بلوجينس_يكسيكوتور_بلوجين_يكسيكوتور_يكسيكوت_بلوجين_فونكتيون` | `feather.plugins.executor.PluginExecutor.execute_plugin_function` | دالة |
| `فيثير_بلوجينس_ينستالير_بلوجين_ينستالير` | `feather.plugins.installer.PluginInstaller` | دالة |
| `فيثير_بلوجينس_ينستالير_بلوجين_ينستالير_قائمة_ينستاليد` | `feather.plugins.installer.PluginInstaller.list_installed` | دالة |
| `فيثير_بلوجينس_ينستالير_بلوجين_ينستالير_ينستال` | `feather.plugins.installer.PluginInstaller.install` | دالة |
| `فيثير_داتاباس_موديلس_موديل` | `feather.database.models.Model` | دالة |
| `فيثير_داتاباس_موديلس_موديل_إلى_قاموس` | `feather.database.models.Model.to_dict` | دالة |
| `فيثير_داتاباس_ميجراتيونس_ميجراتيون_ماناجير` | `feather.database.migrations.MigrationManager` | دالة |
| `فيثير_داتاباس_ميجراتيونس_ميجراتيون_ماناجير_إنشاء` | `feather.database.migrations.MigrationManager.create` | دالة |
| `فيثير_داتاباس_ميجراتيونس_ميجراتيون_ماناجير_دونجراد` | `feather.database.migrations.MigrationManager.downgrade` | دالة |
| `فيثير_داتاباس_ميجراتيونس_ميجراتيون_ماناجير_كورينت` | `feather.database.migrations.MigrationManager.current` | دالة |
| `فيثير_داتاباس_ميجراتيونس_ميجراتيون_ماناجير_هيستوري` | `feather.database.migrations.MigrationManager.history` | دالة |
| `فيثير_داتاباس_ميجراتيونس_ميجراتيون_ماناجير_وبجراد` | `feather.database.migrations.MigrationManager.upgrade` | دالة |
| `فيثير_داتاباس_ميجراتيونس_ميجراتيون_ماناجير_ينيت` | `feather.database.migrations.MigrationManager.init` | دالة |
| `فيثير_داتاباس_ورم_ORM_ماناجير` | `feather.database.orm.ORMManager` | دالة |
| `فيثير_داتاباس_ورم_ORM_ماناجير_أسقط_كل` | `feather.database.orm.ORMManager.drop_all` | دالة |
| `فيثير_داتاباس_ورم_ORM_ماناجير_أغلق_سيسيون` | `feather.database.orm.ORMManager.close_session` | دالة |
| `فيثير_داتاباس_ورم_ORM_ماناجير_إنشاء_كل` | `feather.database.orm.ORMManager.create_all` | دالة |
| `فيثير_داتاباس_ورم_ORM_ماناجير_جلب_سيسيون` | `feather.database.orm.ORMManager.get_session` | دالة |
| `فيثير_داتاباس_ورم_أساس_موديل` | `feather.database.orm.BaseModel` | دالة |
| `فيثير_داتاباس_ورم_أساس_موديل_إلى_قاموس` | `feather.database.orm.BaseModel.to_dict` | دالة |
| `فيثير_داتاباس_ورم_أساس_موديل_إنشاء` | `feather.database.orm.BaseModel.create` | دالة |
| `فيثير_داتاباس_ورم_أساس_موديل_احذف` | `feather.database.orm.BaseModel.delete` | دالة |
| `فيثير_داتاباس_ورم_أساس_موديل_جلب_حسب_يد` | `feather.database.orm.BaseModel.get_by_id` | دالة |
| `فيثير_داتاباس_ورم_أساس_موديل_حدّث` | `feather.database.orm.BaseModel.update` | دالة |
| `فيثير_داتاباس_ورم_أساس_موديل_كويري` | `feather.database.orm.BaseModel.query` | دالة |
| `فيثير_داتاباس_ورم_كويري_بويلدير` | `feather.database.orm.QueryBuilder` | دالة |
| `فيثير_داتاباس_ورم_كويري_بويلدير_أول` | `feather.database.orm.QueryBuilder.first` | دالة |
| `فيثير_داتاباس_ورم_كويري_بويلدير_حد` | `feather.database.orm.QueryBuilder.limit` | دالة |
| `فيثير_داتاباس_ورم_كويري_بويلدير_صفّي` | `feather.database.orm.QueryBuilder.filter` | دالة |
| `فيثير_داتاباس_ورم_كويري_بويلدير_صفّي_حسب` | `feather.database.orm.QueryBuilder.filter_by` | دالة |
| `فيثير_داتاباس_ورم_كويري_بويلدير_عدد` | `feather.database.orm.QueryBuilder.count` | دالة |
| `فيثير_داتاباس_ورم_كويري_بويلدير_كل` | `feather.database.orm.QueryBuilder.all` | دالة |
| `فيثير_داتاباس_ورم_كويري_بويلدير_واحد` | `feather.database.orm.QueryBuilder.one` | دالة |
| `فيثير_داتاباس_ورم_كويري_بويلدير_واحد_ور_لاشيء` | `feather.database.orm.QueryBuilder.one_or_none` | دالة |
| `فيثير_داتاباس_ورم_كويري_بويلدير_وردير_حسب` | `feather.database.orm.QueryBuilder.order_by` | دالة |
| `فيثير_داتاباس_ورم_كويري_بويلدير_وفسيت` | `feather.database.orm.QueryBuilder.offset` | دالة |
| `فيثير_ديف_سيرفير_ديف_سيرفير` | `feather.dev_server.DevServer` | دالة |
| `فيثير_ديف_سيرفير_ديف_سيرفير_شغّل` | `feather.dev_server.DevServer.run` | دالة |
| `فيثير_ديف_سيرفير_شغّل_ديف_سيرفير` | `feather.dev_server.run_dev_server` | دالة |
| `فيثير_ديف_سيرفير_هوت_ريلود_هاندلير` | `feather.dev_server.HotReloadHandler` | دالة |
| `فيثير_ديف_سيرفير_هوت_ريلود_هاندلير_بدء_اب` | `feather.dev_server.HotReloadHandler.start_app` | دالة |
| `فيثير_ديف_سيرفير_هوت_ريلود_هاندلير_عند_موديفيد` | `feather.dev_server.HotReloadHandler.on_modified` | دالة |
| `فيثير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_باكيند` | `feather.cache.CacheBackend` | دالة |
| `فيثير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_باكيند_احذف` | `feather.cache.CacheBackend.delete` | دالة |
| `فيثير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_باكيند_امسح` | `feather.cache.CacheBackend.clear` | دالة |
| `فيثير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_باكيند_جلب` | `feather.cache.CacheBackend.get` | دالة |
| `فيثير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_باكيند_ضبط` | `feather.cache.CacheBackend.set` | دالة |
| `فيثير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير` | `feather.cache.CacheManager` | دالة |
| `فيثير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_احذف` | `feather.cache.CacheManager.delete` | دالة |
| `فيثير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_امسح` | `feather.cache.CacheManager.clear` | دالة |
| `فيثير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_جلب` | `feather.cache.CacheManager.get` | دالة |
| `فيثير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_ضبط` | `feather.cache.CacheManager.set` | دالة |
| `فيثير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_مخزّن` | `feather.cache.CacheManager.cached` | دالة |
| `فيثير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_ميمويز` | `feather.cache.CacheManager.memoize` | دالة |
| `فيثير_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة` | `feather.cache.RedisCache` | دالة |
| `فيثير_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة_احذف` | `feather.cache.RedisCache.delete` | دالة |
| `فيثير_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة_امسح` | `feather.cache.RedisCache.clear` | دالة |
| `فيثير_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة_جلب` | `feather.cache.RedisCache.get` | دالة |
| `فيثير_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة_ضبط` | `feather.cache.RedisCache.set` | دالة |
| `فيثير_ذاكرة_مؤقتة_ميموري_ذاكرة_مؤقتة` | `feather.cache.MemoryCache` | دالة |
| `فيثير_ذاكرة_مؤقتة_ميموري_ذاكرة_مؤقتة_احذف` | `feather.cache.MemoryCache.delete` | دالة |
| `فيثير_ذاكرة_مؤقتة_ميموري_ذاكرة_مؤقتة_امسح` | `feather.cache.MemoryCache.clear` | دالة |
| `فيثير_ذاكرة_مؤقتة_ميموري_ذاكرة_مؤقتة_جلب` | `feather.cache.MemoryCache.get` | دالة |
| `فيثير_ذاكرة_مؤقتة_ميموري_ذاكرة_مؤقتة_ضبط` | `feather.cache.MemoryCache.set` | دالة |
| `فيثير_ذاكرة_مؤقتة_وس_ريديس_ذاكرة_مؤقتة` | `feather.cache.use_redis_cache` | دالة |
| `فيثير_رينديرير_هتمل_جينيراتور_HTML_جينيراتور` | `feather.renderer.html_generator.HTMLGenerator` | دالة |
| `فيثير_رينديرير_هتمل_جينيراتور_HTML_جينيراتور_أضف_راو_هتمل` | `feather.renderer.html_generator.HTMLGenerator.add_raw_html` | دالة |
| `فيثير_رينديرير_هتمل_جينيراتور_HTML_جينيراتور_أضف_يليمينت` | `feather.renderer.html_generator.HTMLGenerator.add_element` | دالة |
| `فيثير_رينديرير_هتمل_جينيراتور_HTML_جينيراتور_بدء_كونتينير` | `feather.renderer.html_generator.HTMLGenerator.start_container` | دالة |
| `فيثير_رينديرير_هتمل_جينيراتور_HTML_جينيراتور_جلب_التالي_يد` | `feather.renderer.html_generator.HTMLGenerator.get_next_id` | دالة |
| `فيثير_رينديرير_هتمل_جينيراتور_HTML_جينيراتور_جينيرات_هتمل` | `feather.renderer.html_generator.HTMLGenerator.generate_html` | دالة |
| `فيثير_رينديرير_هتمل_جينيراتور_HTML_جينيراتور_ريسيت` | `feather.renderer.html_generator.HTMLGenerator.reset` | دالة |
| `فيثير_رينديرير_هتمل_جينيراتور_HTML_جينيراتور_نهاية_كونتينير` | `feather.renderer.html_generator.HTMLGenerator.end_container` | دالة |
| `فيثير_رينديرير_هتمل_جينيراتور_جلب_فيثيروي_كس` | `feather.renderer.html_generator.get_featherui_css` | دالة |
| `فيثير_رينديرير_هتمل_جينيراتور_جلب_كورينت_جينيراتور` | `feather.renderer.html_generator.get_current_generator` | دالة |
| `فيثير_رينديرير_هتمل_جينيراتور_هل_فيثيروي_ينابليد` | `feather.renderer.html_generator.is_featherui_enabled` | دالة |
| `فيثير_رينديرير_هتمل_جينيراتور_ينابل_فيثيروي` | `feather.renderer.html_generator.enable_featherui` | دالة |
| `فيثير_سيرفير_فيثير_سيرفير` | `feather.server.FeatherServer` | دالة |
| `فيثير_سيرفير_فيثير_سيرفير_ريندير_باج` | `feather.server.FeatherServer.render_page` | دالة |
| `فيثير_سيرفير_فيثير_سيرفير_سيتوب_راوتيس` | `feather.server.FeatherServer.setup_routes` | دالة |
| `فيثير_سيرفير_فيثير_سيرفير_شغّل` | `feather.server.FeatherServer.run` | دالة |
| `فيثير_كومبونينتس_بوتونس_بوتون` | `feather.components.buttons.button` | دالة |
| `فيثير_كومبونينتس_ديسبلي_اكتب` | `feather.components.display.write` | دالة |
| `فيثير_كومبونينتس_ديسبلي_تابل` | `feather.components.display.table` | دالة |
| `فيثير_كومبونينتس_ديسبلي_كود` | `feather.components.display.code` | دالة |
| `فيثير_كومبونينتس_ديسبلي_متري` | `feather.components.display.metric` | دالة |
| `فيثير_كومبونينتس_ديسبلي_نص` | `feather.components.display.text` | دالة |
| `فيثير_كومبونينتس_ديسبلي_هيدير` | `feather.components.display.header` | دالة |
| `فيثير_كومبونينتس_فورمس_فورم` | `feather.components.forms.form` | دالة |
| `فيثير_كومبونينتس_فورمس_فورم_كونتيكست` | `feather.components.forms.FormContext` | دالة |
| `فيثير_كومبونينتس_فيدباك_خطأ` | `feather.components.feedback.error` | دالة |
| `فيثير_كومبونينتس_فيدباك_سوكسيس` | `feather.components.feedback.success` | دالة |
| `فيثير_كومبونينتس_فيدباك_معلومات` | `feather.components.feedback.info` | دالة |
| `فيثير_كومبونينتس_فيدباك_وارنينج` | `feather.components.feedback.warning` | دالة |
| `فيثير_كومبونينتس_لياوت_تيتل` | `feather.components.layout.title` | دالة |
| `فيثير_كومبونينتس_لياوت_كارد` | `feather.components.layout.card` | دالة |
| `فيثير_كومبونينتس_لياوت_كولومنس` | `feather.components.layout.columns` | دالة |
| `فيثير_كومبونينتس_لياوت_كونتينير` | `feather.components.layout.container` | دالة |
| `فيثير_كومبونينتس_ينبوتس_تشيكبوكس` | `feather.components.inputs.checkbox` | دالة |
| `فيثير_كومبونينتس_ينبوتس_تيكستاري` | `feather.components.inputs.textarea` | دالة |
| `فيثير_كومبونينتس_ينبوتس_راديو` | `feather.components.inputs.radio` | دالة |
| `فيثير_كومبونينتس_ينبوتس_سيليكت` | `feather.components.inputs.select` | دالة |
| `فيثير_كومبونينتس_ينبوتس_ينبوت` | `feather.components.inputs.input` | دالة |
| `فيثير_كومبونينتس_ينبوتس_ينبوت_قيمة` | `feather.components.inputs.InputValue` | دالة |
| `فيثير_وتيلس_حالة_جلب_حالة` | `feather.utils.state.get_state` | دالة |
| `فيثير_وتيلس_حالة_حالة_ماناجير` | `feather.utils.state.StateManager` | دالة |
| `فيثير_وتيلس_حالة_حالة_ماناجير_تريجير_ريرون` | `feather.utils.state.StateManager.trigger_rerun` | دالة |
| `فيثير_وتيلس_حالة_حالة_ماناجير_جلب_فورم_بيانات` | `feather.utils.state.StateManager.get_form_data` | دالة |
| `فيثير_وتيلس_حالة_حالة_ماناجير_ضبط_فورم_بيانات` | `feather.utils.state.StateManager.set_form_data` | دالة |
| `فيثير_وتيلس_حالة_حالة_ماناجير_ينيت_سيسيون` | `feather.utils.state.StateManager.init_session` | دالة |
| `فيثير_وتيلس_حالة_ريرون` | `feather.utils.state.rerun` | دالة |
| `فيثير_وتيلس_حالة_ضبط_حالة` | `feather.utils.state.set_state` | دالة |
| `فيثير_وتيلس_فاليداتورس_فاليدات_أدنى_طول` | `feather.utils.validators.validate_min_length` | دالة |
| `فيثير_وتيلس_فاليداتورس_فاليدات_أقصى_طول` | `feather.utils.validators.validate_max_length` | دالة |
| `فيثير_وتيلس_فاليداتورس_فاليدات_ريكويريد` | `feather.utils.validators.validate_required` | دالة |
| `فيثير_وتيلس_فاليداتورس_فاليدات_يميل` | `feather.utils.validators.validate_email` | دالة |
| `فيثير_بلوجينس_ينستالير_افتراضي_إعداد_سيرفير` | `feather.plugins.installer.DEFAULT_CONFIG_SERVER` | ثابت |
