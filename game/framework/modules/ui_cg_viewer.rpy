# ============================================================
#  CG 全屏查看器（P0）
#  ------------------------------------------------------------
#  · 画廊已解锁卡片进入；未解锁卡片在画廊层即锁定，不可进入本屏。
#  · 右上三钮：动态 / 静态 / 隐藏GUI；默认静态。
#      - 动态：有对应 WebM(VP9) 资源才可点；缺资源置灰并标「待补」，不报错。
#      - 隐藏GUI：只留 CG；画面任意处点击一次恢复三钮。
#      - Esc 或鼠标右键退出查看器。
#  · 画幅适配：与对话背景共用核心层 fw_bg_crop_rect() / fw_cover_crop()，
#    cover 填充 + focus_x 焦点裁切；不再按固定档位分支，不逐张手调资源。
#  · 焦点表 WORK_CG_FOCUS：数值 0.0–1.0（或 (focus_x, 理由)）；旧 left/center/right
#    与 0–480 像素口径由核心层 fw_focus_x() 兼容解码；缺项回落 0.5。
# ============================================================

init offset = 2

init python:

    def fv_cg_static_path(cid):
        return "images/cg/%s.webp" % cid

    def fv_cg_motion_path(cid):
        for ext in ("webm", "mp4"):
            p = "images/cg_motion/%s.%s" % (cid, ext)
            try:
                if renpy.loadable(p):
                    return p
            except Exception:
                pass
        return "images/cg_motion/%s.webm" % cid
    def fv_cg_has_motion(cid):
        for ext in ("webm", "mp4"):
            try:
                if renpy.loadable("images/cg_motion/%s.%s" % (cid, ext)):
                    return True
            except Exception:
                pass
        return False
    def fv_cg_focus_x(cid):
        """该 CG 的焦点 x（0.0–1.0）；委托核心层元数据读取，缺项回落 0.5。"""
        return fw_focus_x(cid)

    # 右上功能钮几何：定高、定宽、绝对定位，避免按钮在竖屏被纵向拉伸成竖条。
    FV_CGBTN_H = 56
    FV_CGBTN_GAP = 12


screen fv_cg_viewer(cg, v_gui=True):

    default v_mode = "static"
    # v_gui 是入参（只读初值）；可切换的 GUI 态必须落到 default 变量上，
    # 否则 SetScreenVariable 改写入参不被优化后的屏幕识别，隐藏/恢复 GUI 不生效。
    default _v_gui = v_gui

    $ has_motion = fv_cg_has_motion(cg)
    $ focus = fv_cg_focus_x(cg)
    # 与对话背景同一套 cover + 焦点取景窗口（相对源图分数）；CG 源图口径 2400×1080。
    $ crop = fw_bg_crop_rect(focus, 2400, 1080)

    # 压暗底，避免画廊残影透出
    add Solid("#000000")

    if v_mode == "motion" and has_motion:
        add cg + "_motion":
            xysize (FV_VIEW_W, FV_VIEW_H)
            fit "contain"
            xalign 0.5
            yalign 0.5
    else:
        # 静态 CG：cover 满铺，围绕 focus_x 左右取景；焦点靠边时窗口夹在图内。
        add Transform(fv_cg_static_path(cg),
                      crop=crop,
                      crop_relative=True,
                      xysize=(FV_VIEW_W, FV_VIEW_H),
                      xalign=0.5, yalign=0.5)

    if _v_gui:

        # 右上按钮行：定高、定宽、从右缘反推 x 坐标，纵向不拉伸。
        $ _labels = [
            "动态" if has_motion else "动态（待补）",
            "静态", "隐藏GUI", "返回",
        ]
        $ _widths = [176, 104, 172, 104]
        $ _actions = [
            SetScreenVariable("v_mode", "motion") if has_motion else Notify("动态 CG 待补"),
            SetScreenVariable("v_mode", "static"),
            SetScreenVariable("_v_gui", False),
            Hide("fv_cg_viewer"),
        ]
        $ _sens = [has_motion, True, True, True]
        $ _by = int(fw_margin_y())

        $ _w_total = sum(_widths) + 12 * (len(_widths) - 1)
        hbox:
            xpos int(FV_VIEW_W - FV_SAFE_MARGIN) - _w_total
            ypos _by
            spacing 12

            for _i in range(len(_widths)):
                textbutton _labels[_i]:
                    style "fv_btn"
                    text_style "fv_btn_text"
                    background Solid("#8A6A3A")
                    hover_background Solid("#A8824A")
                    insensitive_background Solid("#4A3F34")
                    xsize _widths[_i]
                    ysize FV_CGBTN_H
                    sensitive _sens[_i]
                    action _actions[_i]
                    text_xalign 0.5
                    text_yalign 0.5

    else:

        # 隐藏 GUI 后：全屏点击层，点任意处恢复三钮。
        button:
            xfill True
            yfill True
            background None
            action SetScreenVariable("_v_gui", True)

    # Esc / 右键退出查看器。
    key "K_ESCAPE" action Hide("fv_cg_viewer")
    key "mouseup_3" action Hide("fv_cg_viewer")
