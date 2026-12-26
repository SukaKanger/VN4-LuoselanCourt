# VN4《洛瑟兰王庭》BGM 槽定义（2026-12-11 BGM 重做；第三方 CC0 1.0 素材入库；来源 G:\UrbanBeasts_Music_CC0；素材自身 CC0 许可，项目本体 MIT）
# 15 类槽 → 8 首物理曲（五类：主菜单/日常/紧张/情感/结局 落在不同物理文件）。
# 切片口径：E:\_vn_fix_20261211\BGM\README.md 第 3 节 VN4 行；路径与 framework/modules/ui_audio.rpy 的 FV_BGM 字典一一对应（带 bgm_ 前缀）。
# 授权台账：docs\audio_license_ledger.md；哈希台账：E:\_vn_fix_20261211\VN4\bgm\_audio_hash_ledger.csv
init offset = 4

# 主菜单 / 主题
define audio.bgm_title         = "audio/bgm/oga_SuperHero_original.ogg"
# 日常 / 宫廷日间 / 宫廷日常备选
define audio.bgm_day           = "audio/bgm/oga_TownTheme.mp3"
define audio.bgm_campus         = "audio/bgm/oga_the_field_of_dreams.mp3"
# 悬疑 / 调查 / 孤寂 / 雨夜 / 尾声（长氛围）
define audio.bgm_investigate   = "audio/bgm/oga_the_field_of_dreams.mp3"
define audio.bgm_suspense       = "audio/bgm/oga_Snowfall_Looped_ver_0.ogg"
define audio.bgm_lonely         = "audio/bgm/oga_Snowfall_Looped_ver_0.ogg"
define audio.bgm_rain           = "audio/bgm/oga_Snowfall_Looped_ver_0.ogg"
define audio.bgm_coda           = "audio/bgm/oga_Snowfall_Looped_ver_0.ogg"
# 紧张 / 冲突 / 坏结局
define audio.bgm_tension        = "audio/bgm/oga_SuperHero_original_no_Intro.ogg"
define audio.bgm_ending_bad     = "audio/bgm/oga_SuperHero_original_no_Intro.ogg"
# 揭示 / 真结局
define audio.bgm_reveal         = "audio/bgm/oga_Superhero_violin.ogg"
define audio.bgm_ending_true    = "audio/bgm/oga_Superhero_violin.ogg"
# 温情 / 回忆
define audio.bgm_memory         = "audio/bgm/oga_Snowfall_0.ogg"
define audio.bgm_warm           = "audio/bgm/oga_Snowfall_0.ogg"
# 隐藏结局
define audio.bgm_ending_hidden  = "audio/bgm/oga_Superhero_violin_no_intro.ogg"
