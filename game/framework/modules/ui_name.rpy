# ============================================================================
#  FluffVN shared UI · 主角命名（P0）
#  ----------------------------------------------------------------------------
#  · 开局先进取名页；1–4 字，中文 / 英文 / 数字 / 下划线可输；留空走本部默认名。
#  · 持久化键带 vn4 前缀，各部独立，绝不串部。
#  · 文案按本部宫廷权谋主题撰写，不套用校园措辞。
#
#  调用契约（Ren'Py call screen 语义，不许再挂 MainMenu()）：
#    本屏由 `call screen` 挂起，退路必须用 Return() 把明确返回值交回调用点，
#    由调用点读 `_return` 分支；MainMenu() / 裸 Hide 都不会结束 call 上下文，
#    流程挂起后底层无场景即纯黑屏。
#      · 提交成功 → Return(("ok", 名字))；留空同样走 ok，由调用点清 pending，
#        apply 阶段回退本部默认名（默认名规则不变）。
#      · 取消（BACK / ESC / 系统菜单 / 框外点按 / 「再想想」）→ Return(("cancel", None))。
# ============================================================================

init python:
    import time as _time

    # 临时分层埋点：仅记日志、不改行为；定位完成后整段移除。
    # 运行 id：进程内生成一次，进屏日志与调试浮层共用，便于跨通道对齐。
    _fv_namebt_run = str(int(_time.time() * 1000))

    def fv_namebt_log(msg):
        # SDK 标准通道，直接落 basedir/log.txt；不经自建路径判断、不经皮肤 notify。
        renpy.log("[NAMEBTN] run=%s %s" % (_fv_namebt_run, msg))

    def fv_namebt_mount():
        return getattr(store, "_fv_name_mount", "unknown")


screen fv_name_entry():
    modal True
    zorder 90

    default fv_name_input = persistent.vn4_last_given
    on "show" action [
        SetScreenVariable("fv_name_input", persistent.vn4_last_given),
        Function(fv_namebt_log, "mount=%s run=%s" % (fv_namebt_mount(), _fv_namebt_run)),
        Show("fv_dbg_overlay"),
    ]
    on "hide" action Hide("fv_dbg_overlay")

    add Solid("#0E0A08CC")

    $ _nm = fw_metrics()
    $ _np = _nm["portrait"]
    $ _nf_w = int(min(820.0, _nm["safe_w"] - 2.0 * _nm["margin_x"]))
    $ _nf_h = int(min(530.0, _nm["safe_h"] - 2.0 * _nm["margin_y"]))
    $ _ni_w = _nf_w - 108

    # 框外点按退路：透明整屏按钮，点面板之外同样走取消契约；面板内按钮/输入框优先命中。
    button:
        xfill True
        yfill True
        background None
        action Return(("cancel", None))

    frame:
        xalign 0.5
        yalign 0.5
        xsize _nf_w
        ysize _nf_h
        background "fv_slice_section"
        padding (54, 44, 54, 34)

        vbox:
            spacing 14

            text "LOTHRAN COURT / REGISTRATION" size 12 color FV_GOLD_SOFT kerning 5
            text "登入名籍" size 34 color FV_PAPER kerning 4 font gui.bold_text_font
            add Solid(FV_GOLD) xsize 96 ysize 2

            null height 6

            text "王庭卷宗上要录下你所用的名字。此后文书、对答与存档，都以此名记你。" size 19 color FV_INK line_spacing 9 font gui.text_font
            text "限 1–4 字；中文、英文、数字、下划线可输入。留空则沿用默认名「[WORK_DEFAULT_PLAYER]」。" size 15 color FV_DIM font "fonts/NotoSerifCJKsc-Light.otf" line_spacing 5

            null height 4

            hbox:
                spacing 10
                yalign 0.5

                frame:
                    xysize (_ni_w, 66)
                    background Solid("#161310")
                    padding (18, 8)
                    use fv_text_input_box("fv_name_input", length=4, size=34)

            null height 8

            if _np:
                vbox:
                    spacing 16
                    xalign 0.5
                    yalign 0.5

                    textbutton "落笔，入庭":
                        style "fv_btn"
                        text_style "fv_btn_text"
                        text_color FV_PAPER_HI
                        text_hover_color FV_GOLD_SOFT
                        text_size 22
                        action [Function(_fv_dbg_bump),
                                Function(fv_namebt_log, "clicked ok name=%r" % fv_name_input),
                                Return(("ok", fv_name_input))]

                    textbutton "再想想":
                        style "fv_quick_button"
                        text_style "fv_quick_button_text"
                        text_size 19
                        action [Function(_fv_dbg_bump),
                                Function(fv_namebt_log, "cancel button clicked"),
                                Return(("cancel", None))]
            else:
                hbox:
                    spacing 20
                    xalign 0.5
                    yalign 0.5

                    textbutton "落笔，入庭":
                        style "fv_btn"
                        text_style "fv_btn_text"
                        text_color FV_PAPER_HI
                        text_hover_color FV_GOLD_SOFT
                        text_size 22
                        action [Function(_fv_dbg_bump),
                                Function(fv_namebt_log, "clicked ok name=%r" % fv_name_input),
                                Return(("ok", fv_name_input))]

                    # 取消钮：纯文字，与确认钮留 20 间距。
                    textbutton "再想想":
                        style "fv_quick_button"
                        text_style "fv_quick_button_text"
                        text_size 19
                        action [Function(_fv_dbg_bump),
                                Function(fv_namebt_log, "cancel button clicked"),
                                Return(("cancel", None))]

    # 键盘兜底：输入框内外，Enter / 小回车都走同一提交 Action；当下名字取自屏内变量。
    key "input_enter" action Return(("ok", fv_name_input))
    key "K_RETURN" action Return(("ok", fv_name_input))
    key "K_KP_ENTER" action Return(("ok", fv_name_input))

    # 退路：ESC / 系统菜单走 cancel。Android 硬件返回键是 K_AC_BACK——SDK 默认把它
    # 挂在 rollback 上（00keymap.rpy:39），`key "back"` 在 keymap 里并无对应动作，
    # 必须显式绑 K_AC_BACK 到 cancel。IME 聚焦时首按被触屏键盘收走、先收起键盘；
    # 键盘收起后再按返回键才落到本屏 cancel 回主菜单（Ren'Py 侧读不到 IME 开合状态，
    # 故不显式做两阶段判断，靠键位让渡自然实现「先收键盘、再退出」）。
    key "game_menu" action Return(("cancel", None))
    key "K_ESCAPE" action Return(("cancel", None))
    key "K_AC_BACK" action Return(("cancel", None))
