Last updated: 2026-12-08

# مكتبة the_council للغة APL

مكتبة runner للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `runner`.

## التثبيت

```
عمار مكتبة تحميل the_council
```

أو من داخل مشروعك:

```apl
استورد runner
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `runner`، فلازم تكون متسطبة:

```
pip install the-council
```

## الكلمات اللي بتضيفها

**54 عنصراً عربياً** (الدوال: 46، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `رونير_اجينت_حمّل_اجينتس` | `runner.agent.load_agents` | دالة |
| `رونير_اجينت_كاونسيل_اجينت` | `runner.agent.CouncilAgent` | دالة |
| `رونير_اجينت_كاونسيل_اجينت_جلب_ريليفانت_كلاش_بوينتس` | `runner.agent.CouncilAgent.get_relevant_clash_points` | دالة |
| `رونير_اجينت_كاونسيل_اجينت_ريسبوند` | `runner.agent.CouncilAgent.respond` | دالة |
| `رونير_اناليز_اناليز_ترانسكريبت` | `runner.analyze.analyze_transcript` | دالة |
| `رونير_بريديكت_اجريجات_بريديكتيونس` | `runner.predict.aggregate_predictions` | دالة |
| `رونير_بريديكت_بلوت_ديستريبوتيون` | `runner.predict.plot_distribution` | دالة |
| `رونير_بريديكت_شغّل_بريديكتيون` | `runner.predict.run_prediction` | دالة |
| `رونير_بريديكت_شغّل_سينجل_سيمولاتيون` | `runner.predict.run_single_simulation` | دالة |
| `رونير_بريديكت_مين` | `runner.predict.main` | دالة |
| `رونير_ثريد_جينيرات_ثريد` | `runner.thread.generate_thread` | دالة |
| `رونير_ثريد_مين` | `runner.thread.main` | دالة |
| `رونير_دياليكتيك_دياليكتيك_راوند` | `runner.dialectic.DialecticRound` | دالة |
| `رونير_دياليكتيك_دياليكتيك_راوند_جلب_راوند_بيانات` | `runner.dialectic.DialecticRound.get_round_data` | دالة |
| `رونير_دياليكتيك_دياليكتيك_راوند_شغّل` | `runner.dialectic.DialecticRound.run` | دالة |
| `رونير_دياليكتيك_شغّل_دياليكتيك` | `runner.dialectic.run_dialectic` | دالة |
| `رونير_دياليكتيك_مين` | `runner.dialectic.main` | دالة |
| `رونير_ديميورج_K_زيرو_كونسول` | `runner.demiurge.KZeroConsole` | دالة |
| `رونير_ديميورج_K_زيرو_كونسول_شغّل` | `runner.demiurge.KZeroConsole.run` | دالة |
| `رونير_ديميورج_مين` | `runner.demiurge.main` | دالة |
| `رونير_ريبورت_جينيرات_ريبورت` | `runner.report.generate_report` | دالة |
| `رونير_ريبورت_مين` | `runner.report.main` | دالة |
| `رونير_فاليدات_فاليدات` | `runner.validate.validate` | دالة |
| `رونير_فيسواليز_إنشاء_اب` | `runner.visualize.create_app` | دالة |
| `رونير_فيسواليز_مين` | `runner.visualize.main` | دالة |
| `رونير_فيسواليز_يكسبورت_ستاتيك_هتمل` | `runner.visualize.export_static_html` | دالة |
| `رونير_كاونسيل_رونير_كاونسيل_رونير` | `runner.council_runner.CouncilRunner` | دالة |
| `رونير_كاونسيل_رونير_كاونسيل_رونير_شغّل` | `runner.council_runner.CouncilRunner.run` | دالة |
| `رونير_كاونسيل_رونير_مين` | `runner.council_runner.main` | دالة |
| `رونير_موديس_جلب_كل_نمط_ناميس` | `runner.modes.get_all_mode_names` | دالة |
| `رونير_موديس_جلب_نمط` | `runner.modes.get_mode` | دالة |
| `رونير_موديس_ديسكوسيون_نمط` | `runner.modes.DiscussionMode` | دالة |
| `رونير_موديس_ديسكوسيون_نمط_جلب_اجينت_سيد` | `runner.modes.DiscussionMode.get_agent_side` | دالة |
| `رونير_موديس_ديسكوسيون_نمط_جلب_ديلفي_ينستروكتيون` | `runner.modes.DiscussionMode.get_delphi_instruction` | دالة |
| `رونير_موديس_ديسكوسيون_نمط_جلب_سيستيم_ينستروكتيون` | `runner.modes.DiscussionMode.get_system_instruction` | دالة |
| `رونير_موديس_ديسكوسيون_نمط_جلب_فاس` | `runner.modes.DiscussionMode.get_phase` | دالة |
| `رونير_موديس_ديسكوسيون_نمط_ريكويريس_فوتينج` | `runner.modes.DiscussionMode.requires_voting` | دالة |
| `رونير_موديس_ديسكوسيون_نمط_سيليكت_سبيكيرس` | `runner.modes.DiscussionMode.select_speakers` | دالة |
| `رونير_موديس_ديسكوسيون_نمط_شاولد_تيرمينات` | `runner.modes.DiscussionMode.should_terminate` | دالة |
| `رونير_موديس_ديسكوسيون_نمط_شغّل_فوت` | `runner.modes.DiscussionMode.run_vote` | دالة |
| `رونير_موديس_قائمة_موديس` | `runner.modes.list_modes` | دالة |
| `رونير_يفولوتيون_يفولوتيون_تراكير` | `runner.evolution.EvolutionTracker` | دالة |
| `رونير_يفولوتيون_يفولوتيون_تراكير_جلب_بريديكتيون` | `runner.evolution.EvolutionTracker.get_prediction` | دالة |
| `رونير_يفولوتيون_يفولوتيون_تراكير_جلب_كونفيرجينك_ريبورت` | `runner.evolution.EvolutionTracker.get_convergence_report` | دالة |
| `رونير_يفولوتيون_يفولوتيون_تراكير_فورمات_ستاتوس` | `runner.evolution.EvolutionTracker.format_status` | دالة |
| `رونير_يفولوتيون_يفولوتيون_تراكير_يكستراكت_بوسيتيون` | `runner.evolution.EvolutionTracker.extract_position` | دالة |
| `رونير_ثريد_MAX_TWEET_LEN` | `runner.thread.MAX_TWEET_LEN` | ثابت |
| `رونير_ديميورج_HELP_TEXT` | `runner.demiurge.HELP_TEXT` | ثابت |
| `رونير_فيسواليز_CARD_COLOR` | `runner.visualize.CARD_COLOR` | ثابت |
| `رونير_فيسواليز_MUTED_TEXT` | `runner.visualize.MUTED_TEXT` | ثابت |
| `رونير_فيسواليز_TEXT_COLOR` | `runner.visualize.TEXT_COLOR` | ثابت |
| `رونير_فيسواليز_اكسينت_COLOR` | `runner.visualize.ACCENT_COLOR` | ثابت |
| `رونير_فيسواليز_باكجراوند_COLOR` | `runner.visualize.BACKGROUND_COLOR` | ثابت |
| `رونير_فيسواليز_بلوتلي_تيمبلات` | `runner.visualize.PLOTLY_TEMPLATE` | ثابت |
