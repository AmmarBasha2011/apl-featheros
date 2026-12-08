"""مولّد تلقائياً — مكتبة featheros لـ APL.

مكتبة feather للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية feather، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FEATHEROS_FUNCS = {
    "فيثير_إعداد_إعداد_ستشيما": "feather.config.ConfigSchema",
    "فيثير_إعداد_إعداد_ماناجير": "feather.config.ConfigManager",
    "فيثير_إعداد_إعداد_ماناجير_جلب": "feather.config.ConfigManager.get",
    "فيثير_إعداد_إعداد_ماناجير_ساف": "feather.config.ConfigManager.save",
    "فيثير_إعداد_إعداد_ماناجير_ضبط": "feather.config.ConfigManager.set",
    "فيثير_إعداد_إعداد_ماناجير_فاليدات": "feather.config.ConfigManager.validate",
    "فيثير_اب_اب": "feather.app.App",
    "فيثير_اب_اب_ابي": "feather.app.App.api",
    "فيثير_اب_اب_باج": "feather.app.App.page",
    "فيثير_اب_اب_شغّل": "feather.app.App.run",
    "فيثير_اب_اب_وس_بلوجين": "feather.app.App.use_plugin",
    "فيثير_ابي_ديكوراتورس_ادمين_ريكويريد": "feather.api.decorators.admin_required",
    "فيثير_ابي_ديكوراتورس_اوث_ريكويريد": "feather.api.decorators.auth_required",
    "فيثير_ابي_ديكوراتورس_ذاكرة_مؤقتة": "feather.api.decorators.cache",
    "فيثير_ابي_ديكوراتورس_فاليدات_ستشيما": "feather.api.decorators.validate_schema",
    "فيثير_ابي_ديكوراتورس_معدل_حد": "feather.api.decorators.rate_limit",
    "فيثير_ابي_راوتيس_API_راوتير": "feather.api.routes.APIRouter",
    "فيثير_ابي_راوتيس_API_راوتير_جسون_ريسبونس": "feather.api.routes.APIRouter.json_response",
    "فيثير_ابي_راوتيس_API_راوتير_خطأ_ريسبونس": "feather.api.routes.APIRouter.error_response",
    "فيثير_ابي_راوتيس_API_راوتير_سوكسيس_ريسبونس": "feather.api.routes.APIRouter.success_response",
    "فيثير_ابي_راوتيس_ابي_هاندلير": "feather.api.routes.api_handler",
    "فيثير_ابي_راوتيس_احذف": "feather.api.routes.delete",
    "فيثير_ابي_راوتيس_بوت": "feather.api.routes.put",
    "فيثير_ابي_راوتيس_بوست": "feather.api.routes.post",
    "فيثير_ابي_راوتيس_جلب": "feather.api.routes.get",
    "فيثير_ابي_راوتيس_راوت": "feather.api.routes.route",
    "فيثير_ابي_راوتيس_فاليدات_ريكويست": "feather.api.routes.validate_request",
    "فيثير_اسينك_سوبورت_اسينك_اب": "feather.async_support.AsyncApp",
    "فيثير_اسينك_سوبورت_اسينك_اب_إنشاء_تاسك": "feather.async_support.AsyncApp.create_task",
    "فيثير_اسينك_سوبورت_اسينك_اب_جاثير": "feather.async_support.AsyncApp.gather",
    "فيثير_اسينك_سوبورت_اسينك_اب_شغّل_اسينك": "feather.async_support.AsyncApp.run_async",
    "فيثير_اسينك_سوبورت_باكجراوند_تاسك": "feather.async_support.background_task",
    "فيثير_اسينك_سوبورت_باكجراوند_تاسك_كويوي": "feather.async_support.BackgroundTaskQueue",
    "فيثير_اسينك_سوبورت_باكجراوند_تاسك_كويوي_إيقاف": "feather.async_support.BackgroundTaskQueue.stop",
    "فيثير_اسينك_سوبورت_باكجراوند_تاسك_كويوي_بدء": "feather.async_support.BackgroundTaskQueue.start",
    "فيثير_اسينك_سوبورت_باكجراوند_تاسك_كويوي_جلب_نتيجة": "feather.async_support.BackgroundTaskQueue.get_result",
    "فيثير_اسينك_سوبورت_باكجراوند_تاسك_كويوي_سوبميت": "feather.async_support.BackgroundTaskQueue.submit",
    "فيثير_اسينك_سوبورت_باكجراوند_تاسك_كويوي_هل_كومبليت": "feather.async_support.BackgroundTaskQueue.is_complete",
    "فيثير_برودوكتيون_اسيت_بيبيلين": "feather.production.AssetPipeline",
    "فيثير_برودوكتيون_اسيت_بيبيلين_بوندل_اسيتس": "feather.production.AssetPipeline.bundle_assets",
    "فيثير_برودوكتيون_اسيت_بيبيلين_جينيرات_ذاكرة_مؤقتة_مانيفيست": "feather.production.AssetPipeline.generate_cache_manifest",
    "فيثير_برودوكتيون_برودوكتيون_إعداد": "feather.production.ProductionConfig",
    "فيثير_برودوكتيون_برودوكتيون_إعداد_إنشاء_هيلث_تشيك_يندبوينت": "feather.production.ProductionConfig.create_health_check_endpoint",
    "فيثير_برودوكتيون_برودوكتيون_إعداد_جينيرات_جونيكورن_إعداد": "feather.production.ProductionConfig.generate_gunicorn_config",
    "فيثير_برودوكتيون_برودوكتيون_إعداد_جينيرات_نجينكس_إعداد": "feather.production.ProductionConfig.generate_nginx_config",
    "فيثير_برودوكتيون_برودوكتيون_إعداد_جينيرات_وفيكورن_إعداد": "feather.production.ProductionConfig.generate_uvicorn_config",
    "فيثير_بلوجينس_ريجيستري_بلوجين_ريجيستري": "feather.plugins.registry.PluginRegistry",
    "فيثير_بلوجينس_ريجيستري_بلوجين_ريجيستري_جلب": "feather.plugins.registry.PluginRegistry.get",
    "فيثير_بلوجينس_ريجيستري_بلوجين_ريجيستري_ريجيستير": "feather.plugins.registry.PluginRegistry.register",
    "فيثير_بلوجينس_ريجيستري_بلوجين_ريجيستري_قائمة_بلوجينس": "feather.plugins.registry.PluginRegistry.list_plugins",
    "فيثير_بلوجينس_ساندبوكس_بلوجين_فاليداتور": "feather.plugins.sandbox.PluginValidator",
    "فيثير_بلوجينس_ساندبوكس_بلوجين_فاليداتور_فاليدات_بلوجين": "feather.plugins.sandbox.PluginValidator.validate_plugin",
    "فيثير_بلوجينس_ساندبوكس_سوبروسيس_ساندبوكس": "feather.plugins.sandbox.SubprocessSandbox",
    "فيثير_بلوجينس_ساندبوكس_سوبروسيس_ساندبوكس_يكسيكوت_فونكتيون": "feather.plugins.sandbox.SubprocessSandbox.execute_function",
    "فيثير_بلوجينس_سيكوريتي_بلوجين_سيكوريتي": "feather.plugins.security.PluginSecurity",
    "فيثير_بلوجينس_سيكوريتي_بلوجين_سيكوريتي_تشيك_بيرميسيونس": "feather.plugins.security.PluginSecurity.check_permissions",
    "فيثير_بلوجينس_سيكوريتي_بلوجين_سيكوريتي_سيجن_بلوجين": "feather.plugins.security.PluginSecurity.sign_plugin",
    "فيثير_بلوجينس_سيكوريتي_بلوجين_سيكوريتي_فيريفي_بلوجين": "feather.plugins.security.PluginSecurity.verify_plugin",
    "فيثير_بلوجينس_سيكوريتي_ساندبوكس": "feather.plugins.security.Sandbox",
    "فيثير_بلوجينس_سيكوريتي_ساندبوكس_يكسيكوت": "feather.plugins.security.Sandbox.execute",
    "فيثير_بلوجينس_فيرسيونينج_ديبيندينسي_ريسولفير": "feather.plugins.versioning.DependencyResolver",
    "فيثير_بلوجينس_فيرسيونينج_ديبيندينسي_ريسولفير_تشيك_ديبيندينسيس": "feather.plugins.versioning.DependencyResolver.check_dependencies",
    "فيثير_بلوجينس_فيرسيونينج_ديبيندينسي_ريسولفير_ريجيستير_ينستاليد": "feather.plugins.versioning.DependencyResolver.register_installed",
    "فيثير_بلوجينس_فيرسيونينج_فيرسيون": "feather.plugins.versioning.Version",
    "فيثير_بلوجينس_فيرسيونينج_فيرسيون_بارس": "feather.plugins.versioning.Version.parse",
    "فيثير_بلوجينس_فيرسيونينج_فيرسيون_كونسترينت": "feather.plugins.versioning.VersionConstraint",
    "فيثير_بلوجينس_فيرسيونينج_فيرسيون_كونسترينت_مطابقات": "feather.plugins.versioning.VersionConstraint.matches",
    "فيثير_بلوجينس_لودير_بلوجين_لودير": "feather.plugins.loader.PluginLoader",
    "فيثير_بلوجينس_لودير_بلوجين_لودير_حمّل_بلوجين": "feather.plugins.loader.PluginLoader.load_plugin",
    "فيثير_بلوجينس_لودير_بلوجين_لودير_ينستال_بلوجين": "feather.plugins.loader.PluginLoader.install_plugin",
    "فيثير_بلوجينس_ماركيتبلاك_بلوجين_ماركيتبلاك": "feather.plugins.marketplace.PluginMarketplace",
    "فيثير_بلوجينس_ماركيتبلاك_بلوجين_ماركيتبلاك_بوبليش_بلوجين": "feather.plugins.marketplace.PluginMarketplace.publish_plugin",
    "فيثير_بلوجينس_ماركيتبلاك_بلوجين_ماركيتبلاك_جلب_بلوجين_معلومات": "feather.plugins.marketplace.PluginMarketplace.get_plugin_info",
    "فيثير_بلوجينس_ماركيتبلاك_بلوجين_ماركيتبلاك_جلب_دونلود_ورل": "feather.plugins.marketplace.PluginMarketplace.get_download_url",
    "فيثير_بلوجينس_ماركيتبلاك_بلوجين_ماركيتبلاك_ديسبلي_سيرتش_ريسولتس": "feather.plugins.marketplace.PluginMarketplace.display_search_results",
    "فيثير_بلوجينس_ماركيتبلاك_بلوجين_ماركيتبلاك_سيرتش": "feather.plugins.marketplace.PluginMarketplace.search",
    "فيثير_بلوجينس_ماركيتبلاك_بلوجين_ماركيتبلاك_قائمة_فيتوريد": "feather.plugins.marketplace.PluginMarketplace.list_featured",
    "فيثير_بلوجينس_ماركيتبلاك_بلوجين_ماركيتبلاك_قائمة_كاتيجوريس": "feather.plugins.marketplace.PluginMarketplace.list_categories",
    "فيثير_بلوجينس_ماركيتبلاك_بلوجين_ماركيتبلاك_ينستال_ويث_فاليداتيون": "feather.plugins.marketplace.PluginMarketplace.install_with_validation",
    "فيثير_بلوجينس_يكسيكوتور_بلوجين_بيرميسيونس": "feather.plugins.executor.PluginPermissions",
    "فيثير_بلوجينس_يكسيكوتور_بلوجين_يكسيكوتور": "feather.plugins.executor.PluginExecutor",
    "فيثير_بلوجينس_يكسيكوتور_بلوجين_يكسيكوتور_تشيك_بيرميسيون": "feather.plugins.executor.PluginExecutor.check_permission",
    "فيثير_بلوجينس_يكسيكوتور_بلوجين_يكسيكوتور_حمّل_بلوجين": "feather.plugins.executor.PluginExecutor.load_plugin",
    "فيثير_بلوجينس_يكسيكوتور_بلوجين_يكسيكوتور_ونلود_بلوجين": "feather.plugins.executor.PluginExecutor.unload_plugin",
    "فيثير_بلوجينس_يكسيكوتور_بلوجين_يكسيكوتور_يكسيكوت_بلوجين_فونكتيون": "feather.plugins.executor.PluginExecutor.execute_plugin_function",
    "فيثير_بلوجينس_ينستالير_بلوجين_ينستالير": "feather.plugins.installer.PluginInstaller",
    "فيثير_بلوجينس_ينستالير_بلوجين_ينستالير_قائمة_ينستاليد": "feather.plugins.installer.PluginInstaller.list_installed",
    "فيثير_بلوجينس_ينستالير_بلوجين_ينستالير_ينستال": "feather.plugins.installer.PluginInstaller.install",
    "فيثير_داتاباس_موديلس_موديل": "feather.database.models.Model",
    "فيثير_داتاباس_موديلس_موديل_إلى_قاموس": "feather.database.models.Model.to_dict",
    "فيثير_داتاباس_ميجراتيونس_ميجراتيون_ماناجير": "feather.database.migrations.MigrationManager",
    "فيثير_داتاباس_ميجراتيونس_ميجراتيون_ماناجير_إنشاء": "feather.database.migrations.MigrationManager.create",
    "فيثير_داتاباس_ميجراتيونس_ميجراتيون_ماناجير_دونجراد": "feather.database.migrations.MigrationManager.downgrade",
    "فيثير_داتاباس_ميجراتيونس_ميجراتيون_ماناجير_كورينت": "feather.database.migrations.MigrationManager.current",
    "فيثير_داتاباس_ميجراتيونس_ميجراتيون_ماناجير_هيستوري": "feather.database.migrations.MigrationManager.history",
    "فيثير_داتاباس_ميجراتيونس_ميجراتيون_ماناجير_وبجراد": "feather.database.migrations.MigrationManager.upgrade",
    "فيثير_داتاباس_ميجراتيونس_ميجراتيون_ماناجير_ينيت": "feather.database.migrations.MigrationManager.init",
    "فيثير_داتاباس_ورم_ORM_ماناجير": "feather.database.orm.ORMManager",
    "فيثير_داتاباس_ورم_ORM_ماناجير_أسقط_كل": "feather.database.orm.ORMManager.drop_all",
    "فيثير_داتاباس_ورم_ORM_ماناجير_أغلق_سيسيون": "feather.database.orm.ORMManager.close_session",
    "فيثير_داتاباس_ورم_ORM_ماناجير_إنشاء_كل": "feather.database.orm.ORMManager.create_all",
    "فيثير_داتاباس_ورم_ORM_ماناجير_جلب_سيسيون": "feather.database.orm.ORMManager.get_session",
    "فيثير_داتاباس_ورم_أساس_موديل": "feather.database.orm.BaseModel",
    "فيثير_داتاباس_ورم_أساس_موديل_إلى_قاموس": "feather.database.orm.BaseModel.to_dict",
    "فيثير_داتاباس_ورم_أساس_موديل_إنشاء": "feather.database.orm.BaseModel.create",
    "فيثير_داتاباس_ورم_أساس_موديل_احذف": "feather.database.orm.BaseModel.delete",
    "فيثير_داتاباس_ورم_أساس_موديل_جلب_حسب_يد": "feather.database.orm.BaseModel.get_by_id",
    "فيثير_داتاباس_ورم_أساس_موديل_حدّث": "feather.database.orm.BaseModel.update",
    "فيثير_داتاباس_ورم_أساس_موديل_كويري": "feather.database.orm.BaseModel.query",
    "فيثير_داتاباس_ورم_كويري_بويلدير": "feather.database.orm.QueryBuilder",
    "فيثير_داتاباس_ورم_كويري_بويلدير_أول": "feather.database.orm.QueryBuilder.first",
    "فيثير_داتاباس_ورم_كويري_بويلدير_حد": "feather.database.orm.QueryBuilder.limit",
    "فيثير_داتاباس_ورم_كويري_بويلدير_صفّي": "feather.database.orm.QueryBuilder.filter",
    "فيثير_داتاباس_ورم_كويري_بويلدير_صفّي_حسب": "feather.database.orm.QueryBuilder.filter_by",
    "فيثير_داتاباس_ورم_كويري_بويلدير_عدد": "feather.database.orm.QueryBuilder.count",
    "فيثير_داتاباس_ورم_كويري_بويلدير_كل": "feather.database.orm.QueryBuilder.all",
    "فيثير_داتاباس_ورم_كويري_بويلدير_واحد": "feather.database.orm.QueryBuilder.one",
    "فيثير_داتاباس_ورم_كويري_بويلدير_واحد_ور_لاشيء": "feather.database.orm.QueryBuilder.one_or_none",
    "فيثير_داتاباس_ورم_كويري_بويلدير_وردير_حسب": "feather.database.orm.QueryBuilder.order_by",
    "فيثير_داتاباس_ورم_كويري_بويلدير_وفسيت": "feather.database.orm.QueryBuilder.offset",
    "فيثير_ديف_سيرفير_ديف_سيرفير": "feather.dev_server.DevServer",
    "فيثير_ديف_سيرفير_ديف_سيرفير_شغّل": "feather.dev_server.DevServer.run",
    "فيثير_ديف_سيرفير_شغّل_ديف_سيرفير": "feather.dev_server.run_dev_server",
    "فيثير_ديف_سيرفير_هوت_ريلود_هاندلير": "feather.dev_server.HotReloadHandler",
    "فيثير_ديف_سيرفير_هوت_ريلود_هاندلير_بدء_اب": "feather.dev_server.HotReloadHandler.start_app",
    "فيثير_ديف_سيرفير_هوت_ريلود_هاندلير_عند_موديفيد": "feather.dev_server.HotReloadHandler.on_modified",
    "فيثير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_باكيند": "feather.cache.CacheBackend",
    "فيثير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_باكيند_احذف": "feather.cache.CacheBackend.delete",
    "فيثير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_باكيند_امسح": "feather.cache.CacheBackend.clear",
    "فيثير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_باكيند_جلب": "feather.cache.CacheBackend.get",
    "فيثير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_باكيند_ضبط": "feather.cache.CacheBackend.set",
    "فيثير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير": "feather.cache.CacheManager",
    "فيثير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_احذف": "feather.cache.CacheManager.delete",
    "فيثير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_امسح": "feather.cache.CacheManager.clear",
    "فيثير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_جلب": "feather.cache.CacheManager.get",
    "فيثير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_ضبط": "feather.cache.CacheManager.set",
    "فيثير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_مخزّن": "feather.cache.CacheManager.cached",
    "فيثير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ماناجير_ميمويز": "feather.cache.CacheManager.memoize",
    "فيثير_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة": "feather.cache.RedisCache",
    "فيثير_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة_احذف": "feather.cache.RedisCache.delete",
    "فيثير_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة_امسح": "feather.cache.RedisCache.clear",
    "فيثير_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة_جلب": "feather.cache.RedisCache.get",
    "فيثير_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة_ضبط": "feather.cache.RedisCache.set",
    "فيثير_ذاكرة_مؤقتة_ميموري_ذاكرة_مؤقتة": "feather.cache.MemoryCache",
    "فيثير_ذاكرة_مؤقتة_ميموري_ذاكرة_مؤقتة_احذف": "feather.cache.MemoryCache.delete",
    "فيثير_ذاكرة_مؤقتة_ميموري_ذاكرة_مؤقتة_امسح": "feather.cache.MemoryCache.clear",
    "فيثير_ذاكرة_مؤقتة_ميموري_ذاكرة_مؤقتة_جلب": "feather.cache.MemoryCache.get",
    "فيثير_ذاكرة_مؤقتة_ميموري_ذاكرة_مؤقتة_ضبط": "feather.cache.MemoryCache.set",
    "فيثير_ذاكرة_مؤقتة_وس_ريديس_ذاكرة_مؤقتة": "feather.cache.use_redis_cache",
    "فيثير_رينديرير_هتمل_جينيراتور_HTML_جينيراتور": "feather.renderer.html_generator.HTMLGenerator",
    "فيثير_رينديرير_هتمل_جينيراتور_HTML_جينيراتور_أضف_راو_هتمل": "feather.renderer.html_generator.HTMLGenerator.add_raw_html",
    "فيثير_رينديرير_هتمل_جينيراتور_HTML_جينيراتور_أضف_يليمينت": "feather.renderer.html_generator.HTMLGenerator.add_element",
    "فيثير_رينديرير_هتمل_جينيراتور_HTML_جينيراتور_بدء_كونتينير": "feather.renderer.html_generator.HTMLGenerator.start_container",
    "فيثير_رينديرير_هتمل_جينيراتور_HTML_جينيراتور_جلب_التالي_يد": "feather.renderer.html_generator.HTMLGenerator.get_next_id",
    "فيثير_رينديرير_هتمل_جينيراتور_HTML_جينيراتور_جينيرات_هتمل": "feather.renderer.html_generator.HTMLGenerator.generate_html",
    "فيثير_رينديرير_هتمل_جينيراتور_HTML_جينيراتور_ريسيت": "feather.renderer.html_generator.HTMLGenerator.reset",
    "فيثير_رينديرير_هتمل_جينيراتور_HTML_جينيراتور_نهاية_كونتينير": "feather.renderer.html_generator.HTMLGenerator.end_container",
    "فيثير_رينديرير_هتمل_جينيراتور_جلب_فيثيروي_كس": "feather.renderer.html_generator.get_featherui_css",
    "فيثير_رينديرير_هتمل_جينيراتور_جلب_كورينت_جينيراتور": "feather.renderer.html_generator.get_current_generator",
    "فيثير_رينديرير_هتمل_جينيراتور_هل_فيثيروي_ينابليد": "feather.renderer.html_generator.is_featherui_enabled",
    "فيثير_رينديرير_هتمل_جينيراتور_ينابل_فيثيروي": "feather.renderer.html_generator.enable_featherui",
    "فيثير_سيرفير_فيثير_سيرفير": "feather.server.FeatherServer",
    "فيثير_سيرفير_فيثير_سيرفير_ريندير_باج": "feather.server.FeatherServer.render_page",
    "فيثير_سيرفير_فيثير_سيرفير_سيتوب_راوتيس": "feather.server.FeatherServer.setup_routes",
    "فيثير_سيرفير_فيثير_سيرفير_شغّل": "feather.server.FeatherServer.run",
    "فيثير_كومبونينتس_بوتونس_بوتون": "feather.components.buttons.button",
    "فيثير_كومبونينتس_ديسبلي_اكتب": "feather.components.display.write",
    "فيثير_كومبونينتس_ديسبلي_تابل": "feather.components.display.table",
    "فيثير_كومبونينتس_ديسبلي_كود": "feather.components.display.code",
    "فيثير_كومبونينتس_ديسبلي_متري": "feather.components.display.metric",
    "فيثير_كومبونينتس_ديسبلي_نص": "feather.components.display.text",
    "فيثير_كومبونينتس_ديسبلي_هيدير": "feather.components.display.header",
    "فيثير_كومبونينتس_فورمس_فورم": "feather.components.forms.form",
    "فيثير_كومبونينتس_فورمس_فورم_كونتيكست": "feather.components.forms.FormContext",
    "فيثير_كومبونينتس_فيدباك_خطأ": "feather.components.feedback.error",
    "فيثير_كومبونينتس_فيدباك_سوكسيس": "feather.components.feedback.success",
    "فيثير_كومبونينتس_فيدباك_معلومات": "feather.components.feedback.info",
    "فيثير_كومبونينتس_فيدباك_وارنينج": "feather.components.feedback.warning",
    "فيثير_كومبونينتس_لياوت_تيتل": "feather.components.layout.title",
    "فيثير_كومبونينتس_لياوت_كارد": "feather.components.layout.card",
    "فيثير_كومبونينتس_لياوت_كولومنس": "feather.components.layout.columns",
    "فيثير_كومبونينتس_لياوت_كونتينير": "feather.components.layout.container",
    "فيثير_كومبونينتس_ينبوتس_تشيكبوكس": "feather.components.inputs.checkbox",
    "فيثير_كومبونينتس_ينبوتس_تيكستاري": "feather.components.inputs.textarea",
    "فيثير_كومبونينتس_ينبوتس_راديو": "feather.components.inputs.radio",
    "فيثير_كومبونينتس_ينبوتس_سيليكت": "feather.components.inputs.select",
    "فيثير_كومبونينتس_ينبوتس_ينبوت": "feather.components.inputs.input",
    "فيثير_كومبونينتس_ينبوتس_ينبوت_قيمة": "feather.components.inputs.InputValue",
    "فيثير_وتيلس_حالة_جلب_حالة": "feather.utils.state.get_state",
    "فيثير_وتيلس_حالة_حالة_ماناجير": "feather.utils.state.StateManager",
    "فيثير_وتيلس_حالة_حالة_ماناجير_تريجير_ريرون": "feather.utils.state.StateManager.trigger_rerun",
    "فيثير_وتيلس_حالة_حالة_ماناجير_جلب_فورم_بيانات": "feather.utils.state.StateManager.get_form_data",
    "فيثير_وتيلس_حالة_حالة_ماناجير_ضبط_فورم_بيانات": "feather.utils.state.StateManager.set_form_data",
    "فيثير_وتيلس_حالة_حالة_ماناجير_ينيت_سيسيون": "feather.utils.state.StateManager.init_session",
    "فيثير_وتيلس_حالة_ريرون": "feather.utils.state.rerun",
    "فيثير_وتيلس_حالة_ضبط_حالة": "feather.utils.state.set_state",
    "فيثير_وتيلس_فاليداتورس_فاليدات_أدنى_طول": "feather.utils.validators.validate_min_length",
    "فيثير_وتيلس_فاليداتورس_فاليدات_أقصى_طول": "feather.utils.validators.validate_max_length",
    "فيثير_وتيلس_فاليداتورس_فاليدات_ريكويريد": "feather.utils.validators.validate_required",
    "فيثير_وتيلس_فاليداتورس_فاليدات_يميل": "feather.utils.validators.validate_email",
}

FEATHEROS_CONSTS = {
    "فيثير_بلوجينس_ينستالير_افتراضي_إعداد_سيرفير": "feather.plugins.installer.DEFAULT_CONFIG_SERVER",
}

IMPORT_MODULES = ['feather', 'feather.api.decorators', 'feather.api.routes', 'feather.app', 'feather.async_support', 'feather.cache', 'feather.components.buttons', 'feather.components.display', 'feather.components.feedback', 'feather.components.forms', 'feather.components.inputs', 'feather.components.layout', 'feather.config', 'feather.database.db', 'feather.database.migrations', 'feather.database.models', 'feather.database.orm', 'feather.dev_server', 'feather.plugins.executor', 'feather.plugins.installer', 'feather.plugins.loader', 'feather.plugins.marketplace', 'feather.plugins.registry', 'feather.plugins.sandbox', 'feather.plugins.security', 'feather.plugins.versioning', 'feather.production', 'feather.renderer.html_generator', 'feather.server', 'feather.utils.state', 'feather.utils.validators']
IMPORT_CHECK = r"(?<![\w.])(?:feather)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FEATHEROS_HELP = [
    "# featheros - مكتبة feather للغة APL",
]

_FEATHEROS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _featheros_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FEATHEROS_CONSTS:
        return FEATHEROS_CONSTS[word]
    if word in FEATHEROS_FUNCS:
        return FEATHEROS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FEATHEROS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FEATHEROS_TOKEN.sub(_featheros_replace, text)
