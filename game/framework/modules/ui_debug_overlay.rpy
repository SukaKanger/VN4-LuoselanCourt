# ============================================================================
#  diagnostic overlay · 默认关闭；仅在环境变量 FV_DEBUG_OVERLAY=1 或
#  persistent._fv_dbg_overlay=True 时打开（取证 / 排查用）。
#  不走皮肤 notify、不依赖自建文件兜底：
#   · 独立 screen，zorder 999，左上角深底浅字，内容仅 ASCII/数字；
#   · timer 0.1s 刷新，实时显示触摸坐标与焦点对象，切开三种情况：
#       POS 不动            → 触控没进 SDL；
#       POS 动但 FOCUS 落错 → 触控进了但按钮被压住；
#       FOCUS 落在确认钮、HIT 不涨 → 按钮 action 没触发。
#  开关：环境变量 FV_DEBUG_OVERLAY=1，或 persistent._fv_dbg_overlay=True；默认不开。
# ============================================================================

init python:
    import os as _os

    # 启用 SDK 标准日志通道：renpy.log 直接写 basedir/log.txt。
    config.log = "log.txt"
    config.clear_log = False

    store._fv_dbg_hit = 0

    def _fv_dbg_on():
        # 默认不开；仅环境变量或 persistent 显式开启才显示浮层。
        if _os.environ.get("FV_DEBUG_OVERLAY", "") == "1":
            return True
        return bool(getattr(persistent, "_fv_dbg_overlay", False))

    def _fv_dbg_bump():
        store._fv_dbg_hit = getattr(store, "_fv_dbg_hit", 0) + 1

    def _fv_dbg_focus_name():
        try:
            import renpy.display.focus as _rf
            f = _rf.get_focused()
        except Exception:
            f = None
        if f is None:
            return "-"
        return str(getattr(f, "name", None) or type(f).__name__)

    def _fv_dbg_pos():
        mp = renpy.get_mouse_pos()
        if not mp:
            return (-1, -1)
        return int(mp[0]), int(mp[1])


screen fv_dbg_overlay():
    zorder 999

    if _fv_dbg_on():
        timer 0.1 repeat True action renpy.restart_interaction

        frame:
            xpos 12
            ypos 12
            background Solid("#000000CC")
            padding (10, 8)

            vbox:
                spacing 4
                text "PATH=%s" % fv_namebt_mount() size 16 color "#F6ECD6"
                text "RUN=%s" % _fv_namebt_run size 16 color "#F6ECD6"
                text "HIT=%d" % getattr(store, "_fv_dbg_hit", 0) size 16 color "#F6ECD6"
                $ _dbg_x, _dbg_y = _fv_dbg_pos()
                text "POS=%d,%d FOCUS=%s" % (_dbg_x, _dbg_y, _fv_dbg_focus_name()) size 16 color "#F6ECD6"
