# ============================================================
#  VN4《洛瑟兰王庭》样章链 · 独立临时调试链（2026-12-02）
#  ------------------------------------------------------------
#  · 用途：以改稿 Ch01–Ch03 + 关键场 Ch21 渡口拔剑，跑通一条可点读完、
#    CG01 静态/动态正常出图的实机样板，供七部改稿对照验收。
#  · 纪律：本文件为独立新文件；label 全部 sample_ 前缀；不覆盖既有
#    script.rpy 与既有 label；不改登记/角色定义/立绘标签/gui/配置类文件；
#    不动主菜单入口。
#  · 入口：调试入口 label sample_start（SDK 启动参数 --warp 定位本文件
#    该 label 行，或控制台 jump sample_start）；主菜单入口待工程层改完另接。
#  · 称呼口径（新显示名）→ 工程既有立绘标签（旧标签不改，仅对白层覆盖名）：
#      莱昂·洛瑟兰（金鬃狮王储）  → aidemeng
#      罗伊·灰盾（灰狼持誓者）    → tuomasi
#      维恩·赤袖（赤狐廷臣）      → weilian
#      巴德·铁肩（棕熊将军）      → gefulei
#      肯特·墨尾（黑猫史官）      → xiu
#      罗兰·洛瑟兰（灰狼王叔摄政）→ 工程暂无立绘标签，台词走头像占位，待登记表改完补挂
#  · 取证：SAMPLE_QA=1 时逐屏截图到 CLONE_QA_DIR，结束自动退出；
#    不写正式存档、不解锁正式 CG 图鉴。
# ============================================================

init offset = 5

init python:
    import os
    SAMPLE_QA = os.environ.get("SAMPLE_QA", "") == "1"
    SAMPLE_DIR = os.environ.get("CLONE_QA_DIR", "qa_sample_chain")

    def _sample_shot(name):
        if not SAMPLE_QA:
            return
        try:
            os.makedirs(SAMPLE_DIR, exist_ok=True)
            renpy.screenshot(os.path.join(SAMPLE_DIR, name))
        except Exception:
            data = renpy.screenshot_to_bytes((FV_VIEW_W, FV_VIEW_H))
            if data:
                with open(os.path.join(SAMPLE_DIR, name), "wb") as f:
                    f.write(data)

# CG01 新入库静态与动态（样章专用别名；既有 cg01.webp 不动）。
image sample_cg01_static = "images/sample/cg01_static.png"
image sample_cg01_motion = Movie(play="images/sample/cg01_motion.webm", loop=True)


label sample_start:

    $ renpy.config.skipping = None
    $ preferences.skip_unseen = False

    call sample_ch01
    call sample_ch02
    call sample_ch03
    call sample_key_scene
    call sample_end

    if SAMPLE_QA:
        $ renpy.quit()

    return


# ---------- Ch01 · 驾崩夜（内寝西暖阁） ----------
label sample_ch01:

    $ fv_stage_reset()
    scene bg vn4_001 with fade
    $ renpy.pause(0.6, hard=True)

    show screen say(None, "冬月初七的雨夹雪从午后下起，铅皮屋顶一直响到掌灯。")
    $ renpy.pause(1.2, hard=True)
    $ _sample_shot("S01_开场_内寝西暖阁.png")
    hide screen say

    show screen say(None, "榻上的老王金鬃狮卧着，呼吸一日浅过一日；送药的内侍换了三班，殿里的人都放轻了脚步。")
    $ renpy.pause(1.2, hard=True)
    hide screen say

    # CG01 静态出图（新入库金鬃狮静态）
    $ renpy.scene()
    show sample_cg01_static at Transform(xysize=(FV_VIEW_W, FV_VIEW_H), fit="cover", xalign=0.5, yalign=0.5)
    $ renpy.pause(1.4, hard=True)
    $ _sample_shot("S02_CG01静态_老王驾崩.png")

    show screen say(None, "复脉三次，第三次之后，没有人再伸手。")
    $ renpy.pause(1.2, hard=True)
    hide screen say
    hide sample_cg01_static

    scene bg vn4_001 with fade
    $ fv_focus("aidemeng", "serious")
    show screen say("莱昂·洛瑟兰", "内寝门外，岗加倍。")
    $ renpy.pause(1.2, hard=True)
    $ _sample_shot("S03_对白立绘_莱昂.png")
    hide screen say

    $ fv_stage_reset()
    show screen say("罗兰·洛瑟兰", "死讯封七日。钟绳加封。医案封匣。膳照送。")
    $ renpy.pause(1.2, hard=True)
    hide screen say

    # 名条自检拍点：短名「罗兰」单行完整显示（该角色暂无立绘标签，走头像占位，缺口见 ART_GAPS.md）。
    show screen say("罗兰", "（名条自检：短名一行完整显示。）")
    $ renpy.pause(1.2, hard=True)
    $ _sample_shot("S03b_名条自检_罗兰.png")
    hide screen say

    # CG01 动态出图（VP9 WebM，循环播放）
    $ renpy.scene()
    show sample_cg01_motion at Transform(xysize=(FV_VIEW_W, FV_VIEW_H), fit="cover", xalign=0.5, yalign=0.5)
    $ renpy.pause(2.4, hard=True)
    $ _sample_shot("S04_CG01动态_播放中.png")
    $ renpy.pause(1.6, hard=True)
    hide sample_cg01_motion

    return


# ---------- Ch02 · 圣库开匣（圣库） ----------
label sample_ch02:

    $ fv_stage_reset()
    scene bg vn4_004 with fade
    $ renpy.pause(0.6, hard=True)

    show screen say(None, "初十晨，圣库。铜匣摆在石坛上，封蜡完好，匣里的静冠不在。")
    $ renpy.pause(1.2, hard=True)
    hide screen say

    $ fv_focus("xiu", "neutral")
    show screen say("肯特·墨尾", "锁孔无划痕，簧齿无伤。三把钥匙的铜牌錾字都齐，换牌会留锉口。")
    $ renpy.pause(1.2, hard=True)
    $ _sample_shot("S05_对白立绘_肯特.png")
    hide screen say

    $ fv_focus("xiu", "serious")
    show screen say("肯特·墨尾", "封蜡有两次压印。第二遍浅，边缘错开半分。封过之后，启过，又封过。")
    $ renpy.pause(1.2, hard=True)
    hide screen say

    $ fv_focus("aidemeng", "serious")
    show screen say("莱昂·洛瑟兰", "门没破过。是从里面开的。钥匙多，或者人熟。")
    $ renpy.pause(1.2, hard=True)
    $ _sample_shot("S06_对白立绘_莱昂圣库.png")
    hide screen say

    $ fv_stage_reset()
    show screen say("罗兰·洛瑟兰", "归档。连人带册，看住。人到齐之前，谁也不许出城。")
    $ renpy.pause(1.2, hard=True)
    hide screen say

    return


# ---------- Ch03 · 持誓者召回（灰雨隘哨 → 西廊） ----------
label sample_ch03:

    $ fv_stage_reset()
    scene bg vn4_005 with fade
    $ renpy.pause(0.6, hard=True)

    show screen say(None, "冬月十四，灰雨隘落的是雪籽，打在哨墙的木栅上。持誓者罗伊·灰盾在垛口站定。")
    $ renpy.pause(1.2, hard=True)
    $ _sample_shot("S07_对白立绘_罗伊.png")
    hide screen say

    $ fv_focus("tuomasi", "neutral")
    show screen say("罗伊·灰盾", "收档。查一下，十月里有没有发过来别的信。")
    $ renpy.pause(1.2, hard=True)
    hide screen say

    $ fv_focus("tuomasi", "serious")
    show screen say("罗伊·灰盾", "那就不是路慢，是发得晚。")
    $ renpy.pause(1.2, hard=True)
    hide screen say

    scene bg vn4_007 with fade
    $ fv_show("tuomasi", "neutral")
    $ fv_show("aidemeng", "serious")
    $ fv_focus("tuomasi", "neutral")
    show screen say("罗伊·灰盾", "情况是，召书我看明白了。冠，晚了两天的冠。")
    $ renpy.pause(1.2, hard=True)
    $ _sample_shot("S08_双人同框_罗伊莱昂.png")
    hide screen say

    $ fv_focus("aidemeng", "serious")
    show screen say("莱昂·洛瑟兰", "初十发的，路过武库的印。路上走了四天。")
    $ renpy.pause(1.2, hard=True)
    hide screen say

    return


# ---------- 关键场 · Ch21 渡口拔剑（灰河渡） ----------
label sample_key_scene:

    $ fv_stage_reset()
    scene bg vn4_022 with fade
    $ renpy.pause(0.6, hard=True)

    show screen say(None, "Ch21 · 灰河渡。风是从河面上刮过来的，雪沫子横着扫过甲片；石滩平岩上压着两份文书。")
    $ renpy.pause(1.2, hard=True)
    hide screen say

    $ fv_show("gefulei", "neutral")
    $ fv_show("tuomasi", "serious")
    $ fv_focus("gefulei", "neutral")
    show screen say("巴德·铁肩", "持誓者，渡口不是朝堂。有话说在前头，旗往哪边倒，老子这边看得到。")
    $ renpy.pause(1.2, hard=True)
    hide screen say

    $ fv_focus("tuomasi", "serious")
    show screen say("罗伊·灰盾", "换防令不能退。")
    $ renpy.pause(1.2, hard=True)
    hide screen say

    $ fv_focus("aidemeng", "serious")
    show screen say("莱昂·洛瑟兰", "廷臣会这一份，我压下。我是王储，我的手令先于会中口径。")
    $ renpy.pause(1.2, hard=True)
    hide screen say

    $ fv_focus("tuomasi", "serious")
    show screen say("罗伊·灰盾", "我入册那天就没想留退路。")
    $ renpy.pause(1.2, hard=True)
    hide screen say

    # CG22 渡口拔剑（工程既有静态 webp）
    $ renpy.scene()
    show cg22 at Transform(xysize=(FV_VIEW_W, FV_VIEW_H), fit="cover", xalign=0.5, yalign=0.5)
    $ renpy.pause(1.4, hard=True)
    $ _sample_shot("S09_关键场_CG22渡口拔剑.png")

    return


# ---------- 样章收尾 ----------
label sample_end:

    scene bg vn4_022 with fade
    $ fv_stage_reset()
    show screen say(None, "样章链到此贯通：驾崩夜、圣库开匣、持誓者召回、渡口拔剑，四场逐屏出图。")
    $ renpy.pause(2.4, hard=True)
    $ _sample_shot("S10_样章收尾.png")
    hide screen say

    return
