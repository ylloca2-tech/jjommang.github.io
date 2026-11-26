"""외우지마 수학 공통 디자인: 1번 '미드나잇 모던'

모든 에피소드에서 import 해서 쓴다.
    import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
    from theme import *
"""
from manim import *
import numpy as np

# ── 색 ───────────────────────────────────────────────────────
BG_CENTER = "#1E2436"
BG_EDGE = "#0B0D12"
BG_3D = "#10131B"       # 3D 장면용 단색 배경 (그라데이션 이미지는 3D 물체를 가림)
PANEL = "#1A1F2B"
INK = "#F5F7FB"
MUTED = "#8E97AB"
DARK = "#0B0D12"        # 밝은 조각 위 글자색
BLUE = "#5B8CFF"
GREEN = "#2ED3A0"
ORANGE = "#FF9F43"
RED = "#FF5C7A"
GLASS = "#BFD9EE"
WATER = "#4C8DFF"
WATER_TOP = "#9EC3FF"

FONT = "Pretendard"
config.background_color = BG_EDGE


def T(s, size=40, color=INK, w="Bold"):
    """Pretendard 텍스트. w: Regular, Medium, SemiBold, Bold, ExtraBold, Black"""
    if w in ("Bold", "Regular"):
        return Text(s, font=FONT, font_size=size, color=color, weight=BOLD if w == "Bold" else NORMAL)
    return Text(s, font=f"{FONT} {w}", font_size=size, color=color)


def bg():
    """가운데가 살짝 밝은 남색 그라데이션 (2D 장면 전용)."""
    h, w = 540, 960
    y, x = np.mgrid[0:h, 0:w]
    d = np.sqrt(((x - w * 0.5) / w) ** 2 + ((y - h * 0.42) / h) ** 2)
    t = np.clip(d / 0.75, 0, 1)[..., None]
    c0 = np.array([0x1E, 0x24, 0x36]); c1 = np.array([0x0B, 0x0D, 0x12])
    img = (c0 * (1 - t) + c1 * t).astype(np.uint8)
    m = ImageMobject(img).set(height=config.frame_height)
    m.set_z_index(-10)
    return m


def brand_tag():
    dot = Dot(radius=0.06, color=ORANGE)
    return VGroup(dot, T("외우지마 수학", 20, MUTED, "SemiBold")).arrange(RIGHT, buff=0.12).to_corner(DR, buff=0.35)


def kicker(text, color=ORANGE):
    return T(text, 24, color, "SemiBold")


def answer_pill(mob, color=GREEN):
    return RoundedRectangle(corner_radius=0.2, width=mob.width + 0.6, height=mob.height + 0.45,
                            fill_color=color, fill_opacity=0.12, stroke_color=color,
                            stroke_width=2).move_to(mob)


def caption(text, step=None, where=DOWN, accent=ORANGE, size=32):
    """둥근 패널 자막. step="STEP 2" 같은 작은 라벨을 앞에 붙일 수 있다."""
    t = T(text, size, INK, "SemiBold")
    row = VGroup(T(step, 20, accent, "Bold"), t).arrange(RIGHT, buff=0.3) if step else VGroup(t)
    panel = RoundedRectangle(corner_radius=0.28, width=row.width + 0.9, height=row.height + 0.5,
                             fill_color=PANEL, fill_opacity=0.9, stroke_color=WHITE,
                             stroke_width=1, stroke_opacity=0.08)
    row.move_to(panel)
    return VGroup(panel, row).to_edge(where, buff=0.45)


def block(w, h, color, label=None, label_size=44, gap=0.08, radius=0.12, label_color=DARK):
    """둥근 색 블록 + 가운데 글자."""
    r = RoundedRectangle(corner_radius=min(radius, (min(w, h) - gap) / 2 - 0.01),
                         width=w - gap, height=h - gap,
                         fill_color=color, fill_opacity=0.92, stroke_width=0)
    hl = r.copy().set_fill(opacity=0).set_stroke(WHITE, 1.5, 0.22)
    g = VGroup(r, hl)
    if label:
        t = T(label, label_size, label_color, "ExtraBold").move_to(r)
        if t.width > r.width * 0.86:
            t.scale_to_fit_width(r.width * 0.8)
        g.add(t)
    return g
