# ============================================================================
#  VN4《洛瑟兰王庭》· 作品配置（本工程唯一允许手写的配置文件）
#  ----------------------------------------------------------------------------
#  本部独立取值：配色 / 作品标识 / 背景钩子 / 计数 / 命名全部属 VN4，
#  不引用其它部工程，也不回链克隆样机目录。样式 / 点位 / 字号 / 圆角 /
#  间距仍由共享框架层冻结，本文件只允许覆盖下列 WORK_* 项。
# ============================================================================

# ---- 作品标识 ----
define WORK_ID = "vn4"
define WORK_SLUG = "luoselan"
define WORK_TITLE_ZH = "洛瑟兰王庭"
define WORK_TITLE_EN = "TheQuietCrown"
# 纯 ASCII 构建名（可执行名 / 发行标识；目录名由 core/50 按 档位 拼合）
define WORK_BUILD_NAME = "TheQuietCrown"
# Android / 桌面包名，本部独立，与其余六部不重
define WORK_PACKAGE = "com.sukakanger.luoselan"
define WORK_PUBLISHER = "SukaKanger Produced。"

# ---- Logo（路径参数化；七部各挂各的，不共用一张）----
define WORK_LOGO_MASK = "images/branding/logo_hq_vn4.png"
define WORK_LOGO_SRC = "images/branding/logo_hq_vn4.png"
define WORK_LOGO_W = 762
define WORK_LOGO_H = 270

# ---- 版本号档位（单一真值在 core/50_ui_version.rpy 拼合，此处只覆盖档位）----
# 外部版本 1.28.2-5-beta：大版本 1 / 已完成章节 28 / 补丁 2 / 阶段 5-beta。
define WORK_VERSION_MAJOR = 1
define WORK_VERSION_YEAR = 2026
define WORK_VERSION_CHAPTERS = 28
define WORK_VERSION_PATCH = 2
define WORK_VERSION_STAGE = "5-beta"

# ---- 主题配色（11 令牌；键名沿用令牌层约定，取值为 VN4 本部自有配色）----
define WORK_PALETTE = {
    "FV_GOLD":      "#B98A4E",
    "FV_GOLD_SOFT": "#D8B878",
    "FV_GOLD_DIM":  "#8A6A3C",
    "FV_INK":       "#ECE3D2",
    "FV_DIM":       "#B3A68C",
    "FV_FAINT":     "#7C7260",
    "FV_PANEL":     "#181A20",
    "FV_PANEL_HI":  "#23262E",
    "FV_PAPER":     "#E6D9BD",
    "FV_PAPER_HI":  "#F6ECD6",
    "FV_PAPER_INK": "#241D12",
}

# ---- 剧情 / 角色钩子（本部占位；正式立绘与剧本接入期回填）----
define WORK_DEFAULT_PLAYER = "洛珩"
define WORK_NAME_PREFIX = ""
define WORK_PROTAG_TAG = "luohan"
define WORK_NAME_TO_TAG = {
    "埃德蒙": "aidemeng",
    "托马斯": "tuomasi",
    "威廉": "weilian",
    "戈弗雷": "gefulei",
    "休": "xiu",
}
define WORK_BUST_CROP = {
    "aidemeng": (183, 48, 492, 492),
    "gefulei": (576, 44, 527, 527),
    "tuomasi": (346, 58, 380, 380),
    "weilian": (519, 58, 380, 380),
    "xiu": (600, 58, 380, 380),
}

# ---- 背景钩子（指向本部 images_bg.rpy 已入库的背景标签；cover 适配在框架层）----
define WORK_BG_DAY = "bg vn4_014"
define WORK_BG_NIGHT = "bg vn4_001"
define WORK_BG_MENU_DAY = "bg vn4_014"
define WORK_BG_MENU_NIGHT = "bg vn4_024"
define WORK_BG_LOADING = "bg vn4_002"

define WORK_TYPE_SOUND_ENABLED = False
# 逐字打字音绑定（素材全部取自本部既有 audio/ui，不新生成）；留空列表 = 静音。
define WORK_TYPE_TICKS = ["audio/ui/type_1.wav", "audio/ui/type_2.wav", "audio/ui/type_3.wav"]
define WORK_TYPE_TICK_VOLUME = 0.22

# ---- P0 开局三门槛差异绑定 ----
# 现有取名屏名（回灌通用取名组件到位后切换为新组件屏名）。
define WORK_NAME_SCREEN = "fv_name_entry"
# 开局设置页底部主按钮文案（按本部宫廷权谋气质定制，七部不重复）。
define WORK_START_BUTTON = "执笔，入庭听政"

# ---- 发行 / 社交外链（七部统一版式；无独立发行页时走 VLink 兜底）----
define WORK_URL_VLINK  = "https://vlink.cc/sukakanger"
define WORK_URL_ITCH   = ""   # 独立发行页；留空则自动用 VLink 兜底
define WORK_URL_GITHUB = "https://github.com/SukaKanger/VN4-LuoselanCourt"
define WORK_URL_BILI   = "https://space.bilibili.com/"
define WORK_URL_AFDIAN = "https://afdian.com/a/sukakanger"
define WORK_URL_DOUYIN = "https://www.douyin.com/"
define WORK_URL_YUEDONG = ""  # 悦动字体：既有工程/配置未检索到精确链接，先挂同风格按钮记为待补

# ---- 计数口径：必须在 core init -6 读取前生效，故用 init -50 提前赋值 ----
# 版本档位同理：50_ui_version 在 init -6 读取 store.WORK_VERSION_*，
# 普通 define 落地晚于该时机，必须在这里提前写到 store，否则会回退缺省值。
init -50 python:
    store.WORK_VERSION_MAJOR    = 1
    store.WORK_VERSION_YEAR    = 2026
    store.WORK_VERSION_CHAPTERS = 28
    store.WORK_VERSION_PATCH    = 2
    store.WORK_VERSION_STAGE    = "5-beta"
    store.WORK_ID             = "vn4"
    store.WORK_BUILD_NAME     = "TheQuietCrown"
    store.WORK_TITLE_EN       = "TheQuietCrown"
    store.WORK_CHAPTER_TOTAL = 28
    store.WORK_CG_TOTAL      = 31
    store.WORK_ENDING_TOTAL  = 7


# ---------------------------------------------------------------------------
# 作品级 P0 参数位（其余六部照此段复刻；数值均为离线实测，禁止在模块内写死）
# 注意：本段为 Python 数据结构，必须放在 init python 块内；裸赋值在 rpy 顶层
# 不构成合法语句。模块侧一律 getattr(store, "WORK_*") 读取。
# ---------------------------------------------------------------------------

init python:

    # 立绘归一化：每张立绘 RGBA alpha 并集包围盒 (x, y, w, h)，源图 1536×1536（Gen3，2026-12-07 重测）。
    # 由离线 PIL 实测六张表情差分的并集得到（sprite_bbox_VN4.csv）；运行期按
    # 目标可见高度等比缩放，锚点 bottom-center，头顶与脚底完整不切。
    WORK_SPRITE_NORM = {
        "aidemeng": (180, 93, 1175, 1427),
        "tuomasi": (332, 92, 883, 1428),
        "weilian": (476, 92, 581, 1428),
        "gefulei": (509, 91, 519, 1429),
        "xiu": (314, 92, 909, 1429),
    }

    # 基准可见高度（虚拟 px，画布高 1080）：185cm 对应 768px 全身可见（旧 832 留档）。
    WORK_SPRITE_H = 768  # 旧值 832（832 口径留档，20261201 切 768 着色像素基准）
    WORK_SPRITE_REF_CM = 185

    # 各角色身高（cm，取自 03_角色.md / 角色登记表；均为角色卡实写值，无体型档假设）。
    # 可见高 = WORK_SPRITE_H × 角色身高 / WORK_SPRITE_REF_CM；同框保持相对身高比例。
    WORK_SPRITE_HEIGHT_CM = {
        "aidemeng": 198,   # 埃德蒙 白狮 宗主 198cm
        "tuomasi":  190,   # 托马斯 灰狼 近卫 190cm
        "weilian":  182,   # 威廉 赤狐 文官 182cm
        "gefulei":  210,   # 戈弗雷 棕熊 统领 210cm
        "xiu":      165,   # 休 黑猫 记档者 165cm
    }

    # 同框席位目标轮廓间隙（px，区间 24–32）。宽体组合先横向排席；
    # 仍超出安全宽时整组等比轻微缩放，不单独压扁某个角色。
    WORK_SPRITE_GAP_PX = 28

    # 主菜单 Logo：可见 alpha 包围盒 (x, y, w, h)，相对 mask 原画布；
    # 运行期先裁透明边，再按 WORK_LOGO_MAX_H 等比缩宽，不拉伸。
    WORK_LOGO_BBOX       = (269, 244, 1514, 607)
    WORK_LOGO_CENTER_X   = 0.5    # 可见 bbox 中心 x，1920/2400 宽画布同口径，±0.005
    WORK_LOGO_TOP_MARGIN = 60     # 1080 高画布顶部安全边距 48–72px，按作品微调
    WORK_LOGO_MAX_H      = 200    # 高比例 Logo（如 VN5 820×461）可见高 ≤200，按比例缩宽

    # 主角称呼别名表：默认名 洛珩，姓 洛。
    # full        全名，正文写死默认名处整体替换为玩家名；
    # honorific   姓+大人，替换为「玩家姓+大人」；
    # diminutive  小+姓，替换为「小+玩家姓」；
    # title       职称/职务称呼，身份不随玩家名改变，保留原文（仅登记口径）。
    WORK_PLAYER_SURNAME  = "洛"
    WORK_PLAYER_ALIASES = {
        "full":       ["洛珩"],
        "honorific":  ["洛大人"],
        "diminutive": ["小洛"],
        "title":      ["书记官"],
    }

    # CG 焦点表（仅 16:9 档裁切使用；20:9 全画幅不裁，21:9 走 cover 安全裁）：
    #   焦点 left / center / right 对应 2400 源图左裁 0 / 240 / 480 px；
    #   也可写 focus_x 数值（0–480）。理由逐张看图登记，便于复盘。
    WORK_CG_FOCUS = {
        "cg01": ("center", "隔帐一坐一立，主体横亘中轴，两侧帘幔可裁"),
        "cg02": ("center", "案前狮子与执笔黑猫分居中轴两侧，居中裁切两人皆全"),
        "cg03": ("center", "空匣居中下，红披风狮按匣盖，提灯猫侍在右；左右暗角石墙可裁"),
        "cg04": ("center", "蹲地黑猫为主体居中，台阶上白衣狮在右三分之一内仍入画"),
        "cg05": ("right",  "西廊十步外站定：托马斯(狼)在右侧光口受光，埃德蒙狮在左暗部；右裁保右侧主体，左柱暗部可裁"),
        "cg06": ("center", "长桌议会群像，焦点在桌面烛火与中央王座，居中保桌阵"),
        "cg07": ("center", "对案狼压誓约纸边、狐夹册执笔前伸又收，顶光油灯，纸面墨点居中"),
        "cg08": ("center", "沙盘军帐：熊拔旗签换位插深，狼俯案，沙盘地图为视觉中心"),
        "cg09": ("center", "秘档室：黑猫递纸、狼俯案捏接缝对灯芯，展开手记铺案中段，两侧书架暗部可裁"),
        "cg10": ("right",  "铁柜钥匙插锁孔半停：门扇锁孔与猫手在右侧，右裁保门锁与手，左后狼影可裁"),
        "cg11": ("left",   "旧居夜灯：狮推碗、狼双手叠桌沿不饮，断矛壁挂右墙；左裁保近景二人与案碗，右墙兵器可裁"),
        "cg12": ("center", "圣库验冠：狼捧假冠举灯前齿数，案上另置真冠，狐袖手账夹臂后，狮叠手立中后；中轴三人皆全"),
        "cg13": ("right",  "陵道雪夜：托马斯蹲石阶持木尺压靴印量距，主角在右前景；右裁保量靴印主体，左远景火把人影可裁"),
        "cg14": ("left",   "内殿书房夜：狮伏案翻手记、捧暗匣在左前景，狼立门框侧听；左裁保狮与匣，右后门框可裁"),
        "cg15": ("left",   "门籍房：狼腕缠链环在左，狐持册立右，背身文官核环；左裁保腕链主体，右册吏可裁"),
        "cg16": ("center", "案前签署狼居中，右侧背影负卷使者在右段仍入画"),
        "cg17": ("center", "故纸房对蜡：休执蜡饼凑灯下对色滚动，狼俯身，烛炉在右缘；蜡饼纸面居中"),
        "cg18": ("center", "前景披甲狼居中，高台拄杖老者在右段仍入画"),
        "cg19": ("left",   "狱廊门外隔门：靠墙而立的主角在左前景，狱吏添灯在右远端；左裁保靠墙人物，右廊纵深可裁"),
        "cg20": ("center", "大殿受封群像，舞台中央三人为主，居中保台面"),
        "cg21": ("center", "录书黑猫、锁链狼与门旁黑衣人居中段，居中皆全"),
        "cg22": ("center", "雪地双剑交击居中，左右大熊在三分之一内仍入画"),
        "cg23": ("center", "馆舍夜室：三份文书灯下排一列、接纸朝外，狼左猫右，文书铺案中央"),
        "cg24": ("left",   "前景奉盘狼贴左，左裁保住近景；右侧红袍狮子在中段仍入画"),
        "cg25": ("center", "阶前鞠躬狮子与托盘人影居中，居中保仪式构图"),
        "cg26": ("center", "雪门两侧人物分居纵深，居中保门与两人"),
        "cg27": ("center", "跪接王冠群像居中，两侧俯身人影可裁"),
        "cg28": ("center", "案前执笔狮与对座狼居中，后方王座人影居中远景"),
    }
