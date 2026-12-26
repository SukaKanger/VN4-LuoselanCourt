# ============================================================
#  VN4《洛瑟兰王庭》细节 / 反转预热 · 演出层占位（Wave2 · 2026-12-02）
#  ------------------------------------------------------------
#  · 纪律：本文件为独立新文件；label 全部 stage_ 前缀；不接入主线跳转，
#    不改既有 script.rpy / 登记表 / 立绘标签 / gui / 配置类文件。
#  · 调试入口：stage_demo（SDK --warp 定位本文件 stage_demo 行，或控制台
#    jump stage_demo）。QA 环境变量 STAGE_QA=1 时逐屏截图到 CLONE_QA_DIR，
#    链末自动退出；不写正式存档、不解锁正式 CG 图鉴。
#  · 占位口径：缺音频 / 美术资源只在《视觉演出表》登记为缺口，不用占位图
#    冒充满意，不做 TTS；减动效偏好下跳过位移类附加项。
#  · 素材只读复用：CG01 静态 / 动态取自 images/sample/；背景 key 复用既有
#    images_bg 注册；既有 cg01.webp 不覆盖。
# ============================================================

init offset = 5

init python:
    import os
    STAGE_QA = os.environ.get("STAGE_QA", "") == "1"
    STAGE_DIR = os.environ.get("CLONE_QA_DIR", "qa_stage_wave2")

    def _stage_shot(name):
        if not STAGE_QA:
            return
        try:
            os.makedirs(STAGE_DIR, exist_ok=True)
            renpy.screenshot(os.path.join(STAGE_DIR, name))
        except Exception:
            pass


# ---------- 本地只读别名（不改动既有图片注册） ----------
image stage_cg01_static = "images/sample/cg01_static.png"
image stage_cg01_motion = Movie(play="images/sample/cg01_motion.webm", loop=True)
image stage_black = Solid("#000000")
image stage_flash_white = Solid("#FFFFFF")
image stage_shake_overlay = Solid("#FFFFFF", alpha=0.0)


# 轻震屏占位 ATL：整台震屏待工程层 fv_shake 接入；本轮仅以轻位移占位，
# 挂在一层极淡遮罩上，不移动舞台立绘与背景。
transform stage_shake_atl:
    xoffset 0
    yoffset 0
    parallel:
        easeout 0.36 xoffset 6
        easeout 0.12 xoffset -4
        easeout 0.12 xoffset 0
    parallel:
        easeout 0.36 yoffset 4
        easeout 0.12 yoffset -3
        easeout 0.12 yoffset 0


# ST-04 名条外侧点缀：一枚小色点 + 短划线。纯装饰层，
# 跟随右下侧像名签锚点；不改 say 屏名条字数与既有布局。
screen stage_name_tag_dot():
    zorder 120
    add Solid("#C8A45D") xysize (10, 10) xalign 1.0 xoffset -168 yalign 1.0 yoffset -158 alpha 0.9
    add Solid("#C8A45D") xysize (26, 3) xalign 1.0 xoffset -152 yalign 1.0 yoffset -154 alpha 0.7


# ---------- 独立调试入口（不接主线） ----------
label stage_demo:

    $ renpy.config.skipping = None
    $ preferences.skip_unseen = False

    call stage_demo_01
    call stage_demo_02
    call stage_demo_03
    call stage_demo_04
    call stage_demo_05

    if STAGE_QA:
        $ renpy.quit()

    return


# ---------- ST-01 · CG01 静态起播 + 黑场淡入 + 动态循环 ----------
label stage_demo_01:

    $ fv_stage_reset()
    scene bg vn4_001 with fade
    $ renpy.pause(0.5, hard=True)

    # 静态落幅
    $ renpy.scene()
    show stage_cg01_static at Transform(xysize=(FV_VIEW_W, FV_VIEW_H), fit="cover", xalign=0.5, yalign=0.5)
    $ renpy.pause(1.2, hard=True)
    hide stage_cg01_static

    # 动态循环起播
    show stage_cg01_motion at Transform(xysize=(FV_VIEW_W, FV_VIEW_H), fit="cover", xalign=0.5, yalign=0.5)
    $ renpy.pause(2.0, hard=True)
    $ _stage_shot("ST01_CG01动态循环.png")
    hide stage_cg01_motion

    return


# ---------- ST-02 · 关键选择后：闪白 + 轻震屏占位 ----------
label stage_demo_02:

    $ fv_stage_reset()
    scene bg vn4_007 with fade
    $ renpy.pause(0.5, hard=True)

    # 闪白：白遮罩淡入再淡出
    show stage_flash_white at Transform(xysize=(FV_VIEW_W, FV_VIEW_H), xalign=0.5, yalign=0.5) zorder 110
    with Dissolve(0.15)
    $ renpy.pause(0.18, hard=True)
    hide stage_flash_white

    # 震屏占位（整台震屏待 fv_shake；本轮位移挂极淡遮罩，减动效下不显位移）
    show stage_shake_overlay at stage_shake_atl, Transform(xysize=(FV_VIEW_W, FV_VIEW_H), xalign=0.5, yalign=0.5) zorder 108
    $ renpy.pause(0.5, hard=True)
    hide stage_shake_overlay
    $ _stage_shot("ST02_闪白震屏占位.png")

    return


# ---------- ST-03 · 章末转场黑场 ----------
label stage_demo_03:

    $ fv_stage_reset()
    scene bg vn4_022 with fade
    $ renpy.pause(0.5, hard=True)

    # 渐黑 -> 短保持（复用框架黑场口径，不硬切整图）
    show stage_black at Transform(xysize=(FV_VIEW_W, FV_VIEW_H), xalign=0.5, yalign=0.5) zorder 90
    with Fade(0.40, 0.0, 0.0, color="#000000")
    $ renpy.pause(0.22, hard=True)
    $ _stage_shot("ST03_章末黑场.png")
    hide stage_black

    return


# ---------- ST-04 · 名条旁细节点缀（不改名条文字与布局） ----------
label stage_demo_04:

    $ fv_stage_reset()
    scene bg vn4_001 with fade
    $ fv_focus("aidemeng", "serious")

    show screen say("莱昂·洛瑟兰", "（名条点缀自检：外侧色点短划线为装饰层，名条文字与布局未改。）")
    show screen stage_name_tag_dot
    $ renpy.pause(1.4, hard=True)
    $ _stage_shot("ST04_名条点缀.png")
    hide screen stage_name_tag_dot
    hide screen say

    return


# ---------- ST-05 · 音效点：钥匙串轻响（封蜡压印音效缺口静默占位） ----------
label stage_demo_05:

    $ fv_stage_reset()
    scene bg vn4_004 with fade
    $ renpy.pause(0.4, hard=True)

    # 既有素材：钥匙串轻响（静默兜底，缺文件不中断占位链）
    python:
        try:
            renpy.sound.play("audio/sfx/keys_jingle.wav", channel="sound", tight=True)
        except Exception:
            pass
    $ renpy.pause(0.8, hard=True)

    # 封蜡压印专用音效缺：本轮静默占位，不冒充满意，不做 TTS（缺口见演出表 ST-05）。
    $ _stage_shot("ST05_音效点占位.png")

    return
