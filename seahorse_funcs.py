"""مولّد تلقائياً — مكتبة seahorse لـ APL.

مكتبة seahorse للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية seahorse، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SEAHORSE_FUNCS = {
    "سيهورس_بلير_بروكسيس_بلير_بروكسي": "seahorse.player.proxies.PlayerProxy",
    "سيهورس_بلير_بروكسيس_بلير_بروكسي_أغلق": "seahorse.player.proxies.PlayerProxy.close",
    "سيهورس_بلير_بروكسيس_بلير_بروكسي_إلى_بلير": "seahorse.player.proxies.PlayerProxy.to_player",
    "سيهورس_بلير_بروكسيس_بلير_بروكسي_بلي": "seahorse.player.proxies.PlayerProxy.play",
    "سيهورس_بلير_بروكسيس_بلير_بروكسي_جلب_اسم": "seahorse.player.proxies.PlayerProxy.get_name",
    "سيهورس_بلير_بروكسيس_بلير_بروكسي_جلب_يد": "seahorse.player.proxies.PlayerProxy.get_id",
    "سيهورس_بلير_بروكسيس_ريموت_بلير_بروكسي": "seahorse.player.proxies.RemotePlayerProxy",
    "سيهورس_بلير_بروكسيس_ريموت_بلير_بروكسي_أغلق": "seahorse.player.proxies.RemotePlayerProxy.close",
    "سيهورس_بلير_بروكسيس_ريموت_بلير_بروكسي_إلى_بلير": "seahorse.player.proxies.RemotePlayerProxy.to_player",
    "سيهورس_بلير_بروكسيس_ريموت_بلير_بروكسي_إلى_جسون": "seahorse.player.proxies.RemotePlayerProxy.to_json",
    "سيهورس_بلير_بروكسيس_ريموت_بلير_بروكسي_بلي": "seahorse.player.proxies.RemotePlayerProxy.play",
    "سيهورس_بلير_بروكسيس_ريموت_بلير_بروكسي_جلب_اسم": "seahorse.player.proxies.RemotePlayerProxy.get_name",
    "سيهورس_بلير_بروكسيس_ريموت_بلير_بروكسي_جلب_يد": "seahorse.player.proxies.RemotePlayerProxy.get_id",
    "سيهورس_بلير_بروكسيس_ريموت_بلير_بروكسي_ريموت_اكتيون": "seahorse.player.proxies.RemotePlayerProxy.remote_action",
    "سيهورس_بلير_بروكسيس_ريموت_بلير_بروكسي_ليستين": "seahorse.player.proxies.RemotePlayerProxy.listen",
    "سيهورس_بلير_بروكسيس_كونتينيريد_بلير_بروكسي": "seahorse.player.proxies.ContaineredPlayerProxy",
    "سيهورس_بلير_بروكسيس_كونتينيريد_بلير_بروكسي_أغلق": "seahorse.player.proxies.ContaineredPlayerProxy.close",
    "سيهورس_بلير_بروكسيس_كونتينيريد_بلير_بروكسي_إلى_بلير": "seahorse.player.proxies.ContaineredPlayerProxy.to_player",
    "سيهورس_بلير_بروكسيس_كونتينيريد_بلير_بروكسي_إلى_جسون": "seahorse.player.proxies.ContaineredPlayerProxy.to_json",
    "سيهورس_بلير_بروكسيس_كونتينيريد_بلير_بروكسي_بلي": "seahorse.player.proxies.ContaineredPlayerProxy.play",
    "سيهورس_بلير_بروكسيس_كونتينيريد_بلير_بروكسي_جلب_اسم": "seahorse.player.proxies.ContaineredPlayerProxy.get_name",
    "سيهورس_بلير_بروكسيس_كونتينيريد_بلير_بروكسي_جلب_يد": "seahorse.player.proxies.ContaineredPlayerProxy.get_id",
    "سيهورس_بلير_بروكسيس_لوكال_بلير_بروكسي": "seahorse.player.proxies.LocalPlayerProxy",
    "سيهورس_بلير_بروكسيس_لوكال_بلير_بروكسي_أغلق": "seahorse.player.proxies.LocalPlayerProxy.close",
    "سيهورس_بلير_بروكسيس_لوكال_بلير_بروكسي_إلى_بلير": "seahorse.player.proxies.LocalPlayerProxy.to_player",
    "سيهورس_بلير_بروكسيس_لوكال_بلير_بروكسي_إلى_جسون": "seahorse.player.proxies.LocalPlayerProxy.to_json",
    "سيهورس_بلير_بروكسيس_لوكال_بلير_بروكسي_بلي": "seahorse.player.proxies.LocalPlayerProxy.play",
    "سيهورس_بلير_بروكسيس_لوكال_بلير_بروكسي_جلب_اسم": "seahorse.player.proxies.LocalPlayerProxy.get_name",
    "سيهورس_بلير_بروكسيس_لوكال_بلير_بروكسي_جلب_يد": "seahorse.player.proxies.LocalPlayerProxy.get_id",
    "سيهورس_بلير_بروكسيس_لوكال_بلير_بروكسي_يفينت_يميتينج": "seahorse.player.proxies.LocalPlayerProxy.event_emitting",
    "سيهورس_بلير_بروكسيس_ينتيراكتيف_بلير_بروكسي": "seahorse.player.proxies.InteractivePlayerProxy",
    "سيهورس_بلير_بروكسيس_ينتيراكتيف_بلير_بروكسي_بلي": "seahorse.player.proxies.InteractivePlayerProxy.play",
    "سيهورس_بلير_بروكسيس_ينتيراكتيف_بلير_بروكسي_شار_سيد": "seahorse.player.proxies.InteractivePlayerProxy.share_sid",
    "سيهورس_بلير_بروكسيس_ينتيراكتيف_بلير_بروكسي_ليستين": "seahorse.player.proxies.InteractivePlayerProxy.listen",
    "سيهورس_بلير_بلير_بلير": "seahorse.player.player.Player",
    "سيهورس_بلير_بلير_بلير_جلب_اسم": "seahorse.player.player.Player.get_name",
    "سيهورس_بلير_بلير_بلير_جلب_يد": "seahorse.player.player.Player.get_id",
    "سيهورس_بلير_بلير_بلير_كومبوت_اكتيون": "seahorse.player.player.Player.compute_action",
    "سيهورس_بلير_كونترينيرس_بلير_كونتينير": "seahorse.player.contrainers.PlayerContainer",
    "سيهورس_بلير_كونترينيرس_بلير_كونتينير_أغلق": "seahorse.player.contrainers.PlayerContainer.close",
    "سيهورس_بلير_كونترينيرس_بلير_كونتينير_إلى_جسون": "seahorse.player.contrainers.PlayerContainer.to_json",
    "سيهورس_بلير_كونترينيرس_بلير_كونتينير_بلي": "seahorse.player.contrainers.PlayerContainer.play",
    "سيهورس_بلير_كونترينيرس_بلير_كونتينير_جلب_اسم": "seahorse.player.contrainers.PlayerContainer.get_name",
    "سيهورس_بلير_كونترينيرس_بلير_كونتينير_جلب_بلير": "seahorse.player.contrainers.PlayerContainer.get_player",
    "سيهورس_بلير_كونترينيرس_بلير_كونتينير_جلب_يد": "seahorse.player.contrainers.PlayerContainer.get_id",
    "سيهورس_بلير_كونترينيرس_كونتينير_بلير_لوب": "seahorse.player.contrainers.container_player_loop",
    "سيهورس_جام_اكتيون_اكتيون": "seahorse.game.action.Action",
    "سيهورس_جام_اكتيون_اكتيون_جلب_ستاتيفول_اكتيون": "seahorse.game.action.Action.get_stateful_action",
    "سيهورس_جام_جام_حالة_جام_حالة": "seahorse.game.game_state.GameState",
    "سيهورس_جام_جام_حالة_جام_حالة_ابلي_اكتيون": "seahorse.game.game_state.GameState.apply_action",
    "سيهورس_جام_جام_حالة_جام_حالة_تشيك_اكتيون": "seahorse.game.game_state.GameState.check_action",
    "سيهورس_جام_جام_حالة_جام_حالة_جلب_اكتيف_بلير": "seahorse.game.game_state.GameState.get_active_player",
    "سيهورس_جام_جام_حالة_جام_حالة_جلب_بلير_سكور": "seahorse.game.game_state.GameState.get_player_score",
    "سيهورس_جام_جام_حالة_جام_حالة_جلب_بليرس": "seahorse.game.game_state.GameState.get_players",
    "سيهورس_جام_جام_حالة_جام_حالة_جلب_بوسيبل_ستاتيفول_اكتيونس": "seahorse.game.game_state.GameState.get_possible_stateful_actions",
    "سيهورس_جام_جام_حالة_جام_حالة_جلب_بوسيبل_ستاتيليس_اكتيونس": "seahorse.game.game_state.GameState.get_possible_stateless_actions",
    "سيهورس_جام_جام_حالة_جام_حالة_جلب_ريب": "seahorse.game.game_state.GameState.get_rep",
    "سيهورس_جام_جام_حالة_جام_حالة_جلب_سكوريس": "seahorse.game.game_state.GameState.get_scores",
    "سيهورس_جام_جام_حالة_جام_حالة_جينيرات_بوسيبل_ستاتيفول_اكتيونس": "seahorse.game.game_state.GameState.generate_possible_stateful_actions",
    "سيهورس_جام_جام_حالة_جام_حالة_جينيرات_بوسيبل_ستاتيليس_اكتيونس": "seahorse.game.game_state.GameState.generate_possible_stateless_actions",
    "سيهورس_جام_جام_حالة_جام_حالة_فروم_جسون": "seahorse.game.game_state.GameState.from_json",
    "سيهورس_جام_جام_حالة_جام_حالة_كومبوت_التالي_بلير": "seahorse.game.game_state.GameState.compute_next_player",
    "سيهورس_جام_جام_حالة_جام_حالة_كومبوت_سكوريس": "seahorse.game.game_state.GameState.compute_scores",
    "سيهورس_جام_جام_حالة_جام_حالة_كونفيرت_جوي_بيانات_إلى_اكتيون_بيانات": "seahorse.game.game_state.GameState.convert_gui_data_to_action_data",
    "سيهورس_جام_جام_حالة_جام_حالة_كونفيرت_ستاتيفول_اكتيون_إلى_ستاتيليس_اكتيون": "seahorse.game.game_state.GameState.convert_stateful_action_to_stateless_action",
    "سيهورس_جام_جام_حالة_جام_حالة_هل_دون": "seahorse.game.game_state.GameState.is_done",
    "سيهورس_جام_جام_لياوت_بورد_بورد": "seahorse.game.game_layout.board.Board",
    "سيهورس_جام_جام_لياوت_بورد_بورد_جلب_بيسيس_بلير": "seahorse.game.game_layout.board.Board.get_pieces_player",
    "سيهورس_جام_جام_لياوت_بورد_بورد_جلب_ديمينسيونس": "seahorse.game.game_layout.board.Board.get_dimensions",
    "سيهورس_جام_جام_لياوت_بورد_بيك": "seahorse.game.game_layout.board.Piece",
    "سيهورس_جام_جام_لياوت_بورد_بيك_إلى_جسون": "seahorse.game.game_layout.board.Piece.to_json",
    "سيهورس_جام_جام_لياوت_بورد_بيك_انسخ": "seahorse.game.game_layout.board.Piece.copy",
    "سيهورس_جام_جام_لياوت_بورد_بيك_جلب_نوع": "seahorse.game.game_layout.board.Piece.get_type",
    "سيهورس_جام_جام_لياوت_بورد_بيك_جلب_ونير_يد": "seahorse.game.game_layout.board.Piece.get_owner_id",
    "سيهورس_جام_جام_لياوت_بورد_بيك_فروم_جسون": "seahorse.game.game_layout.board.Piece.from_json",
    "سيهورس_جام_ريبريسينتاتيون_ريبريسينتاتيون": "seahorse.game.representation.Representation",
    "سيهورس_جام_ريبريسينتاتيون_ريبريسينتاتيون_جد": "seahorse.game.representation.Representation.find",
    "سيهورس_جام_ريبريسينتاتيون_ريبريسينتاتيون_جلب_ينف": "seahorse.game.representation.Representation.get_env",
    "سيهورس_جام_ستاتيفول_اكتيون_ستاتيفول_اكتيون": "seahorse.game.stateful_action.StatefulAction",
    "سيهورس_جام_ستاتيفول_اكتيون_ستاتيفول_اكتيون_إلى_جسون": "seahorse.game.stateful_action.StatefulAction.to_json",
    "سيهورس_جام_ستاتيفول_اكتيون_ستاتيفول_اكتيون_جلب_التالي_جام_حالة": "seahorse.game.stateful_action.StatefulAction.get_next_game_state",
    "سيهورس_جام_ستاتيفول_اكتيون_ستاتيفول_اكتيون_جلب_ستاتيفول_اكتيون": "seahorse.game.stateful_action.StatefulAction.get_stateful_action",
    "سيهورس_جام_ستاتيفول_اكتيون_ستاتيفول_اكتيون_جلب_كورينت_جام_حالة": "seahorse.game.stateful_action.StatefulAction.get_current_game_state",
    "سيهورس_جام_ستاتيفول_اكتيون_ستاتيفول_اكتيون_فروم_جسون": "seahorse.game.stateful_action.StatefulAction.from_json",
    "سيهورس_جام_ستاتيليس_اكتيون_ستاتيليس_اكتيون": "seahorse.game.stateless_action.StatelessAction",
    "سيهورس_جام_ستاتيليس_اكتيون_ستاتيليس_اكتيون_إلى_جسون": "seahorse.game.stateless_action.StatelessAction.to_json",
    "سيهورس_جام_ستاتيليس_اكتيون_ستاتيليس_اكتيون_جلب_ستاتيفول_اكتيون": "seahorse.game.stateless_action.StatelessAction.get_stateful_action",
    "سيهورس_جام_ستاتيليس_اكتيون_ستاتيليس_اكتيون_فروم_جسون": "seahorse.game.stateless_action.StatelessAction.from_json",
    "سيهورس_جام_كوستوم_حالة_كوستوم_حالة": "seahorse.game.custom_stat.CustomStat",
    "سيهورس_جام_ماستير_جام_ماستير": "seahorse.game.master.GameMaster",
    "سيهورس_جام_ماستير_جام_ماستير_بلي_جام": "seahorse.game.master.GameMaster.play_game",
    "سيهورس_جام_ماستير_جام_ماستير_بلي_دومي_جام": "seahorse.game.master.GameMaster.play_dummy_game",
    "سيهورس_جام_ماستير_جام_ماستير_جلب_اسم": "seahorse.game.master.GameMaster.get_name",
    "سيهورس_جام_ماستير_جام_ماستير_جلب_سكوريس": "seahorse.game.master.GameMaster.get_scores",
    "سيهورس_جام_ماستير_جام_ماستير_جلب_كورينت_جام_حالة": "seahorse.game.master.GameMaster.get_current_game_state",
    "سيهورس_جام_ماستير_جام_ماستير_جلب_كوستوم_إحصاءات": "seahorse.game.master.GameMaster.get_custom_stats",
    "سيهورس_جام_ماستير_جام_ماستير_جلب_وينير": "seahorse.game.master.GameMaster.get_winner",
    "سيهورس_جام_ماستير_جام_ماستير_ريكورد_جام": "seahorse.game.master.GameMaster.record_game",
    "سيهورس_جام_ماستير_جام_ماستير_ريكورد_دومي_جام": "seahorse.game.master.GameMaster.record_dummy_game",
    "سيهورس_جام_ماستير_جام_ماستير_ستيب": "seahorse.game.master.GameMaster.step",
    "سيهورس_جام_ماستير_جام_ماستير_كومبوت_كوستوم_إحصاءات": "seahorse.game.master.GameMaster.compute_custom_stats",
    "سيهورس_جام_ماستير_جام_ماستير_كومبوت_وينير": "seahorse.game.master.GameMaster.compute_winner",
    "سيهورس_جام_يو_تدفق_يفينت_سلاف": "seahorse.game.io_stream.EventSlave",
    "سيهورس_جام_يو_تدفق_يفينت_سلاف_أغلق_كونيكتيون": "seahorse.game.io_stream.EventSlave.close_connection",
    "سيهورس_جام_يو_تدفق_يفينت_سلاف_فعّل": "seahorse.game.io_stream.EventSlave.activate",
    "سيهورس_جام_يو_تدفق_يفينت_سلاف_ليستين": "seahorse.game.io_stream.EventSlave.listen",
    "سيهورس_جام_يو_تدفق_يفينت_ماستير": "seahorse.game.io_stream.EventMaster",
    "سيهورس_جام_يو_تدفق_يفينت_ماستير_انتظار_فور_التالي_بلي": "seahorse.game.io_stream.EventMaster.wait_for_next_play",
    "سيهورس_جام_يو_تدفق_يفينت_ماستير_انتظار_فور_يدينتيفيد_كلينت": "seahorse.game.io_stream.EventMaster.wait_for_identified_client",
    "سيهورس_جام_يو_تدفق_يفينت_ماستير_انتظار_فور_يفينت": "seahorse.game.io_stream.EventMaster.wait_for_event",
    "سيهورس_جام_يو_تدفق_يفينت_ماستير_بدء": "seahorse.game.io_stream.EventMaster.start",
    "سيهورس_جام_يو_تدفق_يفينت_ماستير_جلب_ينستانك": "seahorse.game.io_stream.EventMaster.get_instance",
    "سيهورس_وتيلس_جوي_كلينت_GUI_كلينت": "seahorse.utils.gui_client.GUIClient",
    "سيهورس_وتيلس_جوي_كلينت_GUI_كلينت_افتح_ملف": "seahorse.utils.gui_client.GUIClient.open_file",
    "سيهورس_وتيلس_جوي_كلينت_GUI_كلينت_ليستين": "seahorse.utils.gui_client.GUIClient.listen",
    "سيهورس_وتيلس_ريكورديرس_حالة_ريكوردير": "seahorse.utils.recorders.StateRecorder",
    "سيهورس_وتيلس_ريكورديرس_حالة_ريكوردير_ألحق_ستيب": "seahorse.utils.recorders.StateRecorder.append_step",
    "سيهورس_وتيلس_ريكورديرس_حالة_ريكوردير_حدّث_فينال_سوماري": "seahorse.utils.recorders.StateRecorder.update_final_summary",
    "سيهورس_وتيلس_سيرياليزير_سيرياليزابل": "seahorse.utils.serializer.Serializable",
    "سيهورس_وتيلس_سيرياليزير_سيرياليزابل_إلى_جسون": "seahorse.utils.serializer.Serializable.to_json",
    "سيهورس_وتيلس_سيرياليزير_سيرياليزابل_سوب_سيرياليز": "seahorse.utils.serializer.Serializable.sub_serialize",
    "سيهورس_وتيلس_سيرياليزير_سيرياليزابل_فروم_جسون": "seahorse.utils.serializer.Serializable.from_json",
    "سيهورس_وتيلس_كوستوم_يكسيبتيونس_إيقاف_اند_بدء_خطأ": "seahorse.utils.custom_exceptions.StopAndStartError",
    "سيهورس_وتيلس_كوستوم_يكسيبتيونس_اكتيون_نوت_بيرميتيد_خطأ": "seahorse.utils.custom_exceptions.ActionNotPermittedError",
    "سيهورس_وتيلس_كوستوم_يكسيبتيونس_الريدي_رونينج_خطأ": "seahorse.utils.custom_exceptions.AlreadyRunningError",
    "سيهورس_وتيلس_كوستوم_يكسيبتيونس_بلير_دوبليكات_خطأ": "seahorse.utils.custom_exceptions.PlayerDuplicateError",
    "سيهورس_وتيلس_كوستوم_يكسيبتيونس_تيمير_نوت_ينيتياليزيد_خطأ": "seahorse.utils.custom_exceptions.TimerNotInitializedError",
    "سيهورس_وتيلس_كوستوم_يكسيبتيونس_سيهورس_مهلة_خطأ": "seahorse.utils.custom_exceptions.SeahorseTimeoutError",
    "سيهورس_وتيلس_كوستوم_يكسيبتيونس_كونيكتيون_بروبليم_خطأ": "seahorse.utils.custom_exceptions.ConnectionProblemError",
    "سيهورس_وتيلس_كوستوم_يكسيبتيونس_ميثود_نوت_يمبليمينتيد_خطأ": "seahorse.utils.custom_exceptions.MethodNotImplementedError",
    "سيهورس_وتيلس_كوستوم_يكسيبتيونس_نو_جام_حالة_بروفيديد_خطأ": "seahorse.utils.custom_exceptions.NoGameStateProvidedError",
    "سيهورس_وتيلس_كوستوم_يكسيبتيونس_نوت_رونينج_خطأ": "seahorse.utils.custom_exceptions.NotRunningError",
}

SEAHORSE_CONSTS = {
    "سيهورس_بلير_بلير_TYPE_تشيكينج": "seahorse.player.player.TYPE_CHECKING",
    "سيهورس_جام_جام_لياوت_بورد_TYPE_تشيكينج": "seahorse.game.game_layout.board.TYPE_CHECKING",
    "سيهورس_جام_ستاتيفول_اكتيون_TYPE_تشيكينج": "seahorse.game.stateful_action.TYPE_CHECKING",
    "سيهورس_جام_ستاتيليس_اكتيون_TYPE_تشيكينج": "seahorse.game.stateless_action.TYPE_CHECKING",
}

IMPORT_MODULES = ['seahorse', 'seahorse.game.action', 'seahorse.game.custom_stat', 'seahorse.game.game_layout.board', 'seahorse.game.game_state', 'seahorse.game.io_stream', 'seahorse.game.master', 'seahorse.game.representation', 'seahorse.game.stateful_action', 'seahorse.game.stateless_action', 'seahorse.player.contrainers', 'seahorse.player.player', 'seahorse.player.proxies', 'seahorse.utils.custom_exceptions', 'seahorse.utils.gui_client', 'seahorse.utils.recorders', 'seahorse.utils.serializer']
IMPORT_CHECK = r"(?<![\w.])(?:seahorse)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SEAHORSE_HELP = [
    "# seahorse - مكتبة seahorse للغة APL",
]

_SEAHORSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _seahorse_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SEAHORSE_CONSTS:
        return SEAHORSE_CONSTS[word]
    if word in SEAHORSE_FUNCS:
        return SEAHORSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SEAHORSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SEAHORSE_TOKEN.sub(_seahorse_replace, text)
