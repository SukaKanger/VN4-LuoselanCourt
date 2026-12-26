# ---------- 舞台立绘（P0 基准样板：832 基准高 + 等比身高 + alpha 包围盒归一化 + bottom-center 锚点） ----------
# 口径（虚拟画布高 1080，宽 1920–2520）：
#   1. 每张立绘可见区域由离线实测的 RGBA alpha 并集包围盒给出（作品配置
#      WORK_SPRITE_NORM），运行期按目标可见高度等比缩放；不使用固定 zoom，
#      不回退到 VN3 角色表；
#   2. 基准身高：标准成年雄性 185cm 对应基准可见高 WORK_SPRITE_H（VN4 = 832px）。
#      各角色可见高 = 832 × 角色身高 / 185（WORK_SPRITE_HEIGHT_CM），同框保持相对比例；
#      头顶到脚底完整，不裁头、不裁脚；
#   3. 锚点 bottom-center：水平居中于所属席位，垂直贴舞台底；
#   4. 席位规则：先按出场顺序横向排席居中排布；3 人及以上宽体组合若总宽超出安全区，
#      整组等比轻微缩放（不单独压扁某个角色）；相邻轮廓间隙 WORK_SPRITE_GAP_PX（24–32px）。
# 适配：16:9（1920×1080）/ 20:9（2400×1080）/ 21:9 画布；宽幅只放宽席位间距。

init offset = 2

# 舞台跨屏状态（default 声明，存档兼容；勿只在 init python 内建空表）。
default fv_stage_slots = {}
default fv_stage_expr   = {}
default fv_speaker      = None

# 说话者高亮 / 非说话者压暗（与母版同口径；at_list 末段挂色彩变换）。
transform fv_char_focus:
    alpha 1.0
    matrixcolor SaturationMatrix(1.0) * BrightnessMatrix(0.05)

transform fv_char_dim:
    alpha 1.0
    matrixcolor SaturationMatrix(0.45) * BrightnessMatrix(-0.20) * TintMatrix("#D9E2EC")

init python:

    # 作品级包围盒表（work 配置层离线实测）；框架层不内置任何角色表。
    FV_SPRITE_NORM = dict(getattr(store, "WORK_SPRITE_NORM", {}) or {})

    # VN4 主角无立绘；台上 NPC 出场顺序按此表。
    FV_PROTAG_TAGS = set()
    FV_OTHER_ORDER = ["aidemeng", "tuomasi", "weilian", "gefulei", "xiu"]

    FV_DEFAULT_EXPR = {
        "aidemeng": "neutral",
        "tuomasi":  "neutral",
        "weilian":  "neutral",
        "gefulei":  "neutral",
        "xiu":      "neutral",
    }

    # 未知标签兜底缩放基准（源图边长，实测 2048）；不做固定放大。
    FV_SPRITE_SRC = 2048

    # 席位层序：左席在后、右席在前，避免同 zorder 下按 show 顺序随机叠人。
    FV_SLOT_Z = {"left": 0, "center": 1, "right": 2}

    # 演出层（perf_20261208）：全作品统一表情键 / 瞬态表情集合 / 回落基准表情。
    # 瞬态表情（如 surprised）在新一句台词开场时自动回落为基准表情，不卡在上一帧。
    FV_EXPR_KEYS = ["neutral", "angry", "confident", "sad", "surprised", "serious"]
    FV_TRANSIENT_EXPRS = frozenset(["surprised"])
    FV_REST_EXPR = "neutral"

    def fv_expr_normalize(expr):
        """非法 / 未知表情键一律回落基准表情，保证舞台状态可枚举。"""
        if expr in FV_EXPR_KEYS:
            return expr
        return FV_REST_EXPR

    def fv_char_cm(tag):
        """角色身高（cm）；配置表缺省时回落基准身高。"""
        table = getattr(store, "WORK_SPRITE_HEIGHT_CM", {}) or {}
        ref = float(getattr(store, "WORK_SPRITE_REF_CM", 185) or 185)
        return float(table.get(tag, ref))

    def fv_sprite_target_h(tag):
        """角色目标可见高（虚拟 px）：基准 185cm→832，按角色身高等比换算。"""
        base = float(getattr(store, "WORK_SPRITE_H", 832) or 832)
        ref = float(getattr(store, "WORK_SPRITE_REF_CM", 185) or 185)
        return base * fv_char_cm(tag) / ref

    def fv_normalize_tag(tag):
        if tag in FV_SPRITE_NORM:
            return tag
        for t in FV_SPRITE_NORM:
            if tag and tag.startswith(t):
                return t
        return None

    def fv_name_to_tag():
        """显示名 → 立绘 tag 表（作品配置 WORK_NAME_TO_TAG），框架层不硬编码角色名。"""
        return fv_get("name_to_tag") or {}

    def fv_resolve_speaker(who):
        """说活人 → 立绘 tag，全局解析链（say 回调 / 守卫回调共用）。
        顺序：say 语句原始 token（_last_say_who）→ 回调 who（字符串或 Character 对象的 .name）
        → WORK_NAME_TO_TAG 名→tag 表 → 直接按 tag 归一。取不到返回 None（旁白 / 无名配角不上台）。"""
        candidates = []
        raw = getattr(store, "_last_say_who", None)
        if isinstance(raw, str) and raw.strip():
            candidates.append(raw.strip())
        if who is not None:
            if isinstance(who, str):
                if who.strip():
                    candidates.append(who.strip())
            else:
                nm = getattr(who, "name", None)
                if isinstance(nm, str) and nm.strip():
                    candidates.append(nm.strip())
        name_map = fv_name_to_tag()
        for cand in candidates:
            if cand in name_map:
                return name_map[cand]
            t = fv_normalize_tag(cand)
            if t:
                return t
        return None

    def fv_pick_slot(focus, is_protag, count):
        if count <= 1:
            return "center"
        if is_protag:
            return "left"
        return "center" if focus in ("left", "center") else "right"

    def fv_stage_order():
        return list(FV_PROTAG_TAGS) + [t for t in FV_OTHER_ORDER if t in FV_SPRITE_NORM]

    def fv_relayout():
        """只分配席位角色名（用于层序）；水平中心由 _fv_compute_layout 按实测宽计算。"""
        slots = store.fv_stage_slots
        count = len(slots)
        if count <= 1:
            for t, s in slots.items():
                s["slot"] = fv_pick_slot("center", t in FV_PROTAG_TAGS, count)
            return
        order = fv_stage_order()
        if count == 2:
            assign = ["center", "right"]
        else:
            assign = ["left", "center", "right"]
        for t, role in zip(order, assign):
            if t in slots:
                slots[t]["slot"] = role

    def _fv_natural_size(tag):
        """自然（整组未缩放）渲染尺寸 (w, h)，按角色目标可见高等比。"""
        th = fv_sprite_target_h(tag)
        norm = FV_SPRITE_NORM.get(tag)
        if norm:
            bx, by, bw, bh = norm
            zoom = th / float(bh)
            return (bw * zoom, bh * zoom)
        zoom = th / float(FV_SPRITE_SRC)
        return (FV_SPRITE_SRC * zoom, FV_SPRITE_SRC * zoom)

    def _fv_compute_layout():
        """按实测包围盒宽横向居中排席；超安全宽时整组等比轻缩，不单独压扁。
        结果写入 store._fv_stage_layout（tag→中心 x）与 store._fv_stage_group_scale。"""
        slots = store.fv_stage_slots
        order = fv_stage_order()
        present = [t for t in order if t in slots]

        vw = float(renpy.config.screen_width)
        margin = float(fw_margin_x())
        avail = vw - 2.0 * margin
        gap = float(getattr(store, "WORK_SPRITE_GAP_PX", 28) or 28)

        sizes = {t: _fv_natural_size(t) for t in present}
        nat_w = sum(w for w, _ in sizes.values())
        n = len(present)

        group_avail = avail - gap * max(0, n - 1)
        scale = 1.0
        if nat_w > 0 and group_avail < nat_w:
            scale = group_avail / nat_w

        store._fv_stage_group_scale = scale
        layout = {}
        if n == 0:
            store._fv_stage_layout = layout
            return

        scaled_w = {t: sizes[t][0] * scale for t in present}
        total_w = sum(scaled_w.values()) + gap * (n - 1)
        cursor = (vw - total_w) / 2.0
        for t in present:
            w = scaled_w[t]
            layout[t] = cursor + w / 2.0
            cursor += w + gap
        store._fv_stage_layout = layout

    def _fv_compute_facing():
        """按席位横向位置自动判定朝向，写入每个 slot 的 flip。
        规则（auto，默认）：
          · 单人独白：保持源图基线朝向，不翻转；
          · 双人对峙：最左面向右（翻转），最右面向左（不翻）；
          · 三人及以上：最左面向右（翻转），最右面向左（不翻），居中角色向前（不翻）。
        显式 fv_face(tag, "left"/"right") 覆盖自动结果。"""
        slots = store.fv_stage_slots
        layout = getattr(store, "_fv_stage_layout", {}) or {}
        present = sorted(slots.keys(), key=lambda t: layout.get(t, 0))
        for t in slots:
            slots[t]["flip"] = False
        if len(present) >= 2:
            slots[present[0]]["flip"] = True
            slots[present[-1]]["flip"] = False
        for t in slots:
            face = slots[t].get("face", "auto")
            if face == "left":
                slots[t]["flip"] = False
            elif face == "right":
                slots[t]["flip"] = True

    def fv_face(tag, direction="auto"):
        """显式朝向接口：direction ∈ auto / left / right。
        剧本侧等价写法：fv_look_left(tag)、fv_look_right(tag)、fv_face(tag, "right")。"""
        tag = fv_normalize_tag(tag)
        if not tag or tag not in store.fv_stage_slots:
            return
        if direction not in ("auto", "left", "right"):
            direction = "auto"
        store.fv_stage_slots[tag]["face"] = direction
        _fv_compute_facing()
        _fv_rebuild(store.fv_speaker)

    def fv_look_left(tag):
        fv_face(tag, "left")

    def fv_look_right(tag):
        fv_face(tag, "right")

    def fv_face_reset(tag):
        fv_face(tag, "auto")

    def fv_revert_transient():
        """把台上仍处于瞬态表情（默认仅 surprised）的角色回落为基准表情。
        新一句台词开场时由 say 回调统一调用，避免震惊脸卡到下一镜。"""
        slots = store.fv_stage_slots
        changed = False
        for t, s in slots.items():
            if s.get("expr") in FV_TRANSIENT_EXPRS:
                s["expr"] = FV_REST_EXPR
                store.fv_stage_expr[t] = FV_REST_EXPR
                changed = True
        if changed:
            _fv_compute_layout()
            _fv_compute_facing()
            _fv_rebuild(store.fv_speaker)

    def fv_bounce(tag, kind="shock"):
        """显式触发一次强调弹动（kind: shock 震惊 / emphasis 其它强调情绪）。
        不改变表情，只在既有变换链上追加一次性一击回弹变换并重挂；供剧本 / QA 复用。
        减少动画开关或 QA 静态取证模式下回落恒等，不挂弹动。"""
        tag = fv_normalize_tag(tag)
        if not tag or tag not in store.fv_stage_slots:
            return
        reduce = False
        try:
            reduce = bool(fv_effect_reduce())
        except Exception:
            reduce = False
        static = getattr(store, "_fv_qa_static", False)
        z = FV_SLOT_Z.get(store.fv_stage_slots[tag].get("slot", "center"), 1)
        at = _fv_at(tag, tag == store.fv_speaker)
        if not (reduce or static):
            eff = fv_emphasis_bounce if kind == "emphasis" else fv_shock_bounce
            at = at + [eff]
        renpy.show(_fv_image_name(tag), at_list=at, zorder=z)

    def _fv_at(tag, focus):
        """返回 at_list：裁切缩放变换 + 席位定位变换 + 色彩高亮/压暗变换。
        注意：at_list 只挂变换，不挂图片路径；图片由 renpy.show 的两标签图名解析。"""
        slots = store.fv_stage_slots
        s = slots.get(tag) or {}
        scale = getattr(store, "_fv_stage_group_scale", 1.0) or 1.0
        th = fv_sprite_target_h(tag) * scale

        layout = getattr(store, "_fv_stage_layout", {}) or {}
        sh = int(renpy.config.screen_height)
        xc = int(round(layout.get(tag, renpy.config.screen_width / 2.0)))

        # QA / 弹动叠加量：_fv_qa_zoom 额外缩放，_fv_qa_yoff 额外纵向位移（px）。
        # 烘焙进既有裁切 / 定位链，复用其中心 / 底锚点；不另挂独立 Transform，避免锚点
        # 回落默认 (0,0) 导致离屏布局错位。
        extra_zoom = float(getattr(store, "_fv_qa_zoom", 1.0) or 1.0)
        extra_yoff = float(getattr(store, "_fv_qa_yoff", 0.0) or 0.0)

        norm = FV_SPRITE_NORM.get(tag)
        if norm:
            bx, by, bw, bh = norm
            zoom = th / float(bh)
            dw = int(round(bw * zoom * extra_zoom))
            dh = int(round(bh * zoom * extra_zoom))
            # 裁透明边后由 xysize 等比缩到目标可见高；不再叠加 zoom（二者会倍率相乘）。
            crop_t = Transform(crop=(bx, by, bw, bh), xysize=(dw, dh))
        else:
            crop_t = Transform(zoom=th / float(FV_SPRITE_SRC) * extra_zoom)

        pos_t = Transform(xpos=xc, ypos=int(sh), xanchor=0.5, yanchor=1.0,
                          yoffset=-26 + extra_yoff)
        color_t = fv_char_focus if focus else fv_char_dim
        # 朝向翻转：flip=True 时水平镜像（源图基线朝左，翻后朝右）。
        # 锚点固定水平中心，避免 xzoom=-1 绕左边缘镜像把立绘甩出场外。
        flip_t = Transform(xzoom=-1.0 if s.get("flip", False) else 1.0, xanchor=0.5)
        # 震惊弹动：surprised 表情挂一次性一击回弹变换；可复用到其它强调情绪。
        _reduce = False
        try:
            _reduce = bool(fv_effect_reduce())
        except Exception:
            _reduce = False
        _static = getattr(store, "_fv_qa_static", False)
        eff_t = None if (_reduce or _static) else (fv_shock_bounce if s.get("expr") == "surprised" else None)
        at = [crop_t, pos_t, flip_t, color_t]
        if eff_t is not None:
            at.insert(2, eff_t)
        return at

    def _fv_image_name(tag):
        expr = store.fv_stage_slots.get(tag, {}).get("expr") \
            or FV_DEFAULT_EXPR.get(tag, "neutral")
        return "%s %s" % (tag, expr)

    def _fv_rebuild(focus_tag=None):
        """重排后把在场每个角色都按新席位 / 表情重建一遍，只 show 新人会导致旧人留旧席。
        独白（单人在场）且未指定焦点时，默认把在场角色作为焦点，避免单人全程压暗。"""
        slots = store.fv_stage_slots
        _fv_compute_facing()
        if focus_tag is None and len(slots) == 1:
            focus_tag = next(iter(slots))
        for t in list(slots.keys()):
            z = FV_SLOT_Z.get(slots[t].get("slot", "center"), 1)
            renpy.show(_fv_image_name(t), at_list=_fv_at(t, t == focus_tag), zorder=z)

    def fv_show(tag, expr="neutral", focus="center"):
        tag = fv_normalize_tag(tag)
        if not tag:
            return
        expr = fv_expr_normalize(expr)
        store.fv_stage_slots.setdefault(tag, {"expr": expr, "slot": "center", "face": "auto"})
        store.fv_stage_slots[tag]["expr"] = expr
        store.fv_stage_expr[tag] = expr
        fv_relayout()
        _fv_compute_layout()
        _fv_compute_facing()
        _fv_rebuild(tag)

    def fv_hide(tag):
        tag = fv_normalize_tag(tag)
        if not tag:
            return
        store.fv_stage_slots.pop(tag, None)
        store.fv_stage_expr.pop(tag, None)
        fv_relayout()
        _fv_compute_layout()
        renpy.hide(tag)
        _fv_rebuild(store.fv_speaker)

    def fv_clear_stage():
        for tag in list(store.fv_stage_slots.keys()):
            renpy.hide(tag)
        store.fv_stage_slots = {}
        # 表情字典是对话框头像卡的元数据：清台只撤舞台立绘，保留最近说话角色的表情，
        # 避免 scene 回调清空后头像卡回退 neutral（D23 表情同步）。
        store._fv_stage_layout = {}
        store._fv_stage_group_scale = 1.0

    def fv_set_expr(tag, expr):
        tag = fv_normalize_tag(tag)
        if tag in store.fv_stage_slots:
            expr = fv_expr_normalize(expr)
            store.fv_stage_slots[tag]["expr"] = expr
            store.fv_stage_expr[tag] = expr
            _fv_compute_layout()
            _fv_compute_facing()
            _fv_rebuild(store.fv_speaker)

    def fv_stage_tags():
        return list(store.fv_stage_slots.keys())

    def fv_stage_metrics():
        """QA 口径：在场角色实测可见高 px、缩放系数、席位中心 x、左右轮廓与相邻间隙。"""
        slots = store.fv_stage_slots
        order = fv_stage_order()
        present = [t for t in order if t in slots]
        layout = getattr(store, "_fv_stage_layout", {}) or {}
        scale = getattr(store, "_fv_stage_group_scale", 1.0) or 1.0
        gap = float(getattr(store, "WORK_SPRITE_GAP_PX", 28) or 28)
        out = {}
        prev_right = None
        for t in present:
            th = fv_sprite_target_h(t) * scale
            norm = FV_SPRITE_NORM.get(t)
            if norm:
                bx, by, bw, bh = norm
                zoom = th / float(bh)
                w = bw * zoom
            else:
                zoom = th / float(FV_SPRITE_SRC)
                w = th
            xc = layout.get(t, renpy.config.screen_width / 2.0)
            left = xc - w / 2.0
            right = xc + w / 2.0
            gap_px = None if prev_right is None else round(left - prev_right, 1)
            out[t] = {
                "visible_h": round(th, 1),
                "zoom": round(zoom, 4),
                "center_x": round(xc, 1),
                "left": round(left, 1),
                "right": round(right, 1),
                "gap_px": gap_px,
                "group_scale": round(scale, 4),
            }
            prev_right = right
        return out

    def _fv_scene_cast_reset(layer):
        """scene 语句回调：master 层切场景时强制清台，杜绝旧立绘漂浮残留。"""
        if layer in (None, "master"):
            fv_clear_stage()

    if _fv_scene_cast_reset not in config.scene_callbacks:
        config.scene_callbacks.append(_fv_scene_cast_reset)

    # 剧本 / QA 流程沿用的别名：清台 / 聚焦重挂。
    def fv_stage_reset():
        fv_clear_stage()

    def fv_focus(tag, expr="neutral"):
        fv_show(tag, expr, "center")
        store.fv_speaker = tag

    def fv_say_face_callback(event, interact=True, **kwargs):
        if event != "show":
            return
        tag = fv_resolve_speaker(kwargs.get("who"))
        if not tag:
            return
        store.fv_speaker = tag
        # 新一句台词开场：先把上一句残留的瞬态表情（震惊等）回落基准表情。
        fv_revert_transient()
        store.fv_stage_slots.setdefault(tag, {"expr": "neutral", "slot": "center", "face": "auto"})
        if store.fv_stage_slots[tag].get("expr") is None:
            store.fv_stage_slots[tag]["expr"] = "neutral"
        store.fv_stage_expr[tag] = store.fv_stage_slots[tag]["expr"]
        fv_relayout()
        _fv_compute_layout()
        _fv_compute_facing()
        _fv_rebuild(tag)

    def fv_voice_guard_callback(event, interact=True, **kwargs):
        if event != "show":
            return
        tag = fv_resolve_speaker(kwargs.get("who"))
        if not tag:
            return
        store.fv_speaker = tag
        if store.fv_stage_slots.get(tag, {}).get("expr") is None:
            store.fv_stage_slots.setdefault(tag, {"expr": "neutral", "slot": "center", "face": "auto"})
            store.fv_stage_slots[tag]["expr"] = "neutral"
            fv_relayout()
            _fv_compute_layout()
            _fv_compute_facing()
            _fv_rebuild(tag)
        store.fv_stage_expr[tag] = store.fv_stage_slots[tag]["expr"]


init python:
    if fv_say_face_callback not in config.all_character_callbacks:
        config.all_character_callbacks.append(fv_say_face_callback)
    if fv_voice_guard_callback not in config.all_character_callbacks:
        config.all_character_callbacks.append(fv_voice_guard_callback)
