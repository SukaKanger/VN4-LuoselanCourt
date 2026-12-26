# VN4 角色注册补丁（staging 生成；合并时并入作品配置/角色状态模块，可整体回滚）
# char_id 与显示名以总表为准；本文件不保留任何旧稿名。

define aidemeng = Character("埃德蒙", what_color="#FFFFFF")
define tuomasi = Character("托马斯", what_color="#FFFFFF")
define weilian = Character("威廉", what_color="#FFFFFF")
define gefulei = Character("戈弗雷", what_color="#FFFFFF")
define xiu = Character("休", what_color="#FFFFFF")

# 名→tag 映射已并入作品配置 00_work_config.rpy 的 WORK_NAME_TO_TAG，
# 运行期由 ui_hud / ui_stage 经 fv_get("name_to_tag") 读取，本文件不再重复定义。

