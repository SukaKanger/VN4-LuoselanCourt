# GENERATED FROM engine_ui
# source: engine_ui/templates/script.rpy
# engine_rev: 61f0efffba  materialized: 2026-11-29T07:56:06Z
# 禁止在本工程本地编辑样式 / 点位；改动请回引擎单一真源。

# ============================================================
#  FluffVN 引擎 · 极简演示入口（非剧情正文）
#  ------------------------------------------------------------
#  · 仅用于引擎 / 皮肤自检：一段对白 + 一处选项；
#  · 剧情正文由各作品工程在接入期替换本文件；
# ============================================================

init python:
    import os
    import json as _json
    config.keymap["self_voicing"] = []



default persistent.vn4_window_migrated_v4 = False

# Alpha 验收段：记录二选一的落点，供存读档与分支结果核对。
default fv_alpha_choice = ""


label before_main_menu:
    return



label splashscreen:

    $ preferences.self_voicing = False
    # 契约禁令：首启不强制写 preferences.physical_size；画布档位由适配层 init 期一次性绑定，
    # 窗口尺寸交给玩家 / 引擎，不在此处回写。窗口化偏好保留默认（非全屏）。
    if not persistent.vn4_window_migrated_v4:
        $ preferences.fullscreen = False
        $ persistent.vn4_window_migrated_v4 = True

    if not preferences.text_cps or preferences.text_cps > 80:
        $ preferences.text_cps = 28

    # S1 制作方白卡 → S2 引擎白卡 → S3 加载屏（时长沿用母版启动序列口径）
    show screen prod_card
    with None
    $ renpy.pause(0.5, hard=True)
    hide screen prod_card

    show screen fv_splash
    with Dissolve(0.6)
    $ renpy.pause(0.5, hard=True)
    hide screen fv_splash

    call fv_preload_run

    return


# 说明：本工程不定义保留标签 `label main_menu`，主菜单交回 SDK 默认流程。





# ---------- 常规演示入口（Alpha 验收段；正式正文接入期替换） ----------

label start:


    # P0 三门槛：免责同意 → 取名 → 开局设置（共享组件 ui_p0_opening.rpy）。
    call fv_p0_opening

    $ fv_apply_player_name()
    $ fv_stage_reset()
    $ fv_unlock_chapter("ch01")

    # 正文入口：进入第一章。原 Alpha 占位探针完整保留于 vn4_legacy_start（未删除，备查）。
    jump vn4_ch01


label vn4_legacy_start:

    # P0 三门槛：免责同意 → 取名 → 开局设置（共享组件 ui_p0_opening.rpy）。
    call fv_p0_opening

    $ fv_apply_player_name()
    $ fv_stage_reset()
    $ fv_unlock_chapter("ch01")

    scene bg vn4_014 with Fade(0.5, 0.0, 0.5, color="#000000")
    "议事厅的长桌两侧，烛火被穿堂风压得低低的。你按名帖上的记认，在末席站定。"
    "案上摊着一卷还未封缄的名册，两名廷臣先后抬眼看向你。名册扉页录着你的名字：洛珩。"

    $ fv_show("aidemeng", "neutral")
    $ fv_focus("aidemeng", "neutral")
    aidemeng "你就是今晚被领进王庭的那位。案上这卷名册，先看清楚再回话。"

    $ fv_show("tuomasi", "neutral")
    $ fv_focus("tuomasi", "neutral")
    tuomasi "门籍已经录过，只是还没定下由谁引你去圣冕堂。"

    "两人同时看向你。先应谁的话，由你自己选。"

    menu:
        "先接过埃德蒙递来的名册。":
            $ fv_alpha_choice = "aidemeng"
            $ fv_focus("aidemeng", "confident")
            aidemeng "识时务。名册第三页那几个名字，你今晚先记住，别急着落笔。"
        "先随托马斯去廊下回话。":
            $ fv_alpha_choice = "tuomasi"
            $ fv_focus("tuomasi", "serious")
            tuomasi "跟我来。廊上风硬，有些话不宜在厅里当着众人讲。"

    scene bg vn4_024 with Dissolve(0.4)
    $ fv_stage_reset()
    "（旧占位探针段到此为止；后续章节与正式剧情待接入。）"

    return
