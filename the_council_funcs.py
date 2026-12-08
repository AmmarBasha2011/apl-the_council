"""مولّد تلقائياً — مكتبة the_council لـ APL.

مكتبة runner للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية runner، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

THE_COUNCIL_FUNCS = {
    "رونير_اجينت_حمّل_اجينتس": "runner.agent.load_agents",
    "رونير_اجينت_كاونسيل_اجينت": "runner.agent.CouncilAgent",
    "رونير_اجينت_كاونسيل_اجينت_جلب_ريليفانت_كلاش_بوينتس": "runner.agent.CouncilAgent.get_relevant_clash_points",
    "رونير_اجينت_كاونسيل_اجينت_ريسبوند": "runner.agent.CouncilAgent.respond",
    "رونير_اناليز_اناليز_ترانسكريبت": "runner.analyze.analyze_transcript",
    "رونير_بريديكت_اجريجات_بريديكتيونس": "runner.predict.aggregate_predictions",
    "رونير_بريديكت_بلوت_ديستريبوتيون": "runner.predict.plot_distribution",
    "رونير_بريديكت_شغّل_بريديكتيون": "runner.predict.run_prediction",
    "رونير_بريديكت_شغّل_سينجل_سيمولاتيون": "runner.predict.run_single_simulation",
    "رونير_بريديكت_مين": "runner.predict.main",
    "رونير_ثريد_جينيرات_ثريد": "runner.thread.generate_thread",
    "رونير_ثريد_مين": "runner.thread.main",
    "رونير_دياليكتيك_دياليكتيك_راوند": "runner.dialectic.DialecticRound",
    "رونير_دياليكتيك_دياليكتيك_راوند_جلب_راوند_بيانات": "runner.dialectic.DialecticRound.get_round_data",
    "رونير_دياليكتيك_دياليكتيك_راوند_شغّل": "runner.dialectic.DialecticRound.run",
    "رونير_دياليكتيك_شغّل_دياليكتيك": "runner.dialectic.run_dialectic",
    "رونير_دياليكتيك_مين": "runner.dialectic.main",
    "رونير_ديميورج_K_زيرو_كونسول": "runner.demiurge.KZeroConsole",
    "رونير_ديميورج_K_زيرو_كونسول_شغّل": "runner.demiurge.KZeroConsole.run",
    "رونير_ديميورج_مين": "runner.demiurge.main",
    "رونير_ريبورت_جينيرات_ريبورت": "runner.report.generate_report",
    "رونير_ريبورت_مين": "runner.report.main",
    "رونير_فاليدات_فاليدات": "runner.validate.validate",
    "رونير_فيسواليز_إنشاء_اب": "runner.visualize.create_app",
    "رونير_فيسواليز_مين": "runner.visualize.main",
    "رونير_فيسواليز_يكسبورت_ستاتيك_هتمل": "runner.visualize.export_static_html",
    "رونير_كاونسيل_رونير_كاونسيل_رونير": "runner.council_runner.CouncilRunner",
    "رونير_كاونسيل_رونير_كاونسيل_رونير_شغّل": "runner.council_runner.CouncilRunner.run",
    "رونير_كاونسيل_رونير_مين": "runner.council_runner.main",
    "رونير_موديس_جلب_كل_نمط_ناميس": "runner.modes.get_all_mode_names",
    "رونير_موديس_جلب_نمط": "runner.modes.get_mode",
    "رونير_موديس_ديسكوسيون_نمط": "runner.modes.DiscussionMode",
    "رونير_موديس_ديسكوسيون_نمط_جلب_اجينت_سيد": "runner.modes.DiscussionMode.get_agent_side",
    "رونير_موديس_ديسكوسيون_نمط_جلب_ديلفي_ينستروكتيون": "runner.modes.DiscussionMode.get_delphi_instruction",
    "رونير_موديس_ديسكوسيون_نمط_جلب_سيستيم_ينستروكتيون": "runner.modes.DiscussionMode.get_system_instruction",
    "رونير_موديس_ديسكوسيون_نمط_جلب_فاس": "runner.modes.DiscussionMode.get_phase",
    "رونير_موديس_ديسكوسيون_نمط_ريكويريس_فوتينج": "runner.modes.DiscussionMode.requires_voting",
    "رونير_موديس_ديسكوسيون_نمط_سيليكت_سبيكيرس": "runner.modes.DiscussionMode.select_speakers",
    "رونير_موديس_ديسكوسيون_نمط_شاولد_تيرمينات": "runner.modes.DiscussionMode.should_terminate",
    "رونير_موديس_ديسكوسيون_نمط_شغّل_فوت": "runner.modes.DiscussionMode.run_vote",
    "رونير_موديس_قائمة_موديس": "runner.modes.list_modes",
    "رونير_يفولوتيون_يفولوتيون_تراكير": "runner.evolution.EvolutionTracker",
    "رونير_يفولوتيون_يفولوتيون_تراكير_جلب_بريديكتيون": "runner.evolution.EvolutionTracker.get_prediction",
    "رونير_يفولوتيون_يفولوتيون_تراكير_جلب_كونفيرجينك_ريبورت": "runner.evolution.EvolutionTracker.get_convergence_report",
    "رونير_يفولوتيون_يفولوتيون_تراكير_فورمات_ستاتوس": "runner.evolution.EvolutionTracker.format_status",
    "رونير_يفولوتيون_يفولوتيون_تراكير_يكستراكت_بوسيتيون": "runner.evolution.EvolutionTracker.extract_position",
}

THE_COUNCIL_CONSTS = {
    "رونير_ثريد_MAX_TWEET_LEN": "runner.thread.MAX_TWEET_LEN",
    "رونير_ديميورج_HELP_TEXT": "runner.demiurge.HELP_TEXT",
    "رونير_فيسواليز_CARD_COLOR": "runner.visualize.CARD_COLOR",
    "رونير_فيسواليز_MUTED_TEXT": "runner.visualize.MUTED_TEXT",
    "رونير_فيسواليز_TEXT_COLOR": "runner.visualize.TEXT_COLOR",
    "رونير_فيسواليز_اكسينت_COLOR": "runner.visualize.ACCENT_COLOR",
    "رونير_فيسواليز_باكجراوند_COLOR": "runner.visualize.BACKGROUND_COLOR",
    "رونير_فيسواليز_بلوتلي_تيمبلات": "runner.visualize.PLOTLY_TEMPLATE",
}

IMPORT_MODULES = ['runner', 'runner.agent', 'runner.analyze', 'runner.council_runner', 'runner.demiurge', 'runner.dialectic', 'runner.evolution', 'runner.modes', 'runner.predict', 'runner.report', 'runner.thread', 'runner.validate', 'runner.visualize']
IMPORT_CHECK = r"(?<![\w.])(?:runner)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

THE_COUNCIL_HELP = [
    "# the_council - مكتبة runner للغة APL",
]

_THE_COUNCIL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _the_council_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in THE_COUNCIL_CONSTS:
        return THE_COUNCIL_CONSTS[word]
    if word in THE_COUNCIL_FUNCS:
        return THE_COUNCIL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def THE_COUNCIL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _THE_COUNCIL_TOKEN.sub(_the_council_replace, text)
