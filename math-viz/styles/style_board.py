"""외우지마 수학: 디자인 스타일 시안 10종

같은 장면(EP01 정사각형 4조각 + 공식)을 스타일만 바꿔 렌더링한다.
    manim -s -qh style_board.py S01Midnight      # 하나만
    python render_all.sh 참고                      # 전부
"""
from manim import *
import numpy as np

SANS = "Pretendard"
SERIF = "Noto Serif CJK KR"


# ── 배경 이미지 생성 ─────────────────────────────────────────
def grad_img(c0, c1, mode="radial", center=(0.5, 0.42), w=960, h=540):
    y, x = np.mgrid[0:h, 0:w]
    if mode == "radial":
        d = np.sqrt(((x - w * center[0]) / w) ** 2 + ((y - h * center[1]) / h) ** 2)
        t = np.clip(d / 0.75, 0, 1)
    else:  # diagonal
        t = np.clip((x / w * 0.6 + y / h * 0.4), 0, 1)
    t = t[..., None]
    c0 = np.array(c0, float); c1 = np.array(c1, float)
    img = (c0 * (1 - t) + c1 * t).astype(np.uint8)
    m = ImageMobject(img).set(height=config.frame_height)
    m.set_z_index(-10)
    return m


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def grid_lines(step, color, opacity, width=1, major=None, major_opacity=None):
    g = VGroup()
    W, Hh = config.frame_width / 2 + 0.5, config.frame_height / 2 + 0.5
    n = 0
    x = -W
    while x <= W:
        k = round((x + W) / step)
        op = major_opacity if (major and k % major == 0) else opacity
        g.add(Line([x, -Hh, 0], [x, Hh, 0], stroke_color=color, stroke_width=width, stroke_opacity=op))
        x += step
    y = -Hh
    while y <= Hh:
        k = round((y + Hh) / step)
        op = major_opacity if (major and k % major == 0) else opacity
        g.add(Line([-W, y, 0], [W, y, 0], stroke_color=color, stroke_width=width, stroke_opacity=op))
        y += step
    g.set_z_index(-9)
    return g


# ── 스타일 정의 ──────────────────────────────────────────────
# piece: 조각 채우기 색 4개 (a², ab, ab, b²)
STYLES = {
    "S01Midnight": dict(
        name="미드나잇 모던", bg=("grad", "#1E2436", "#0B0D12"),
        font=SANS, ink="#F5F7FB", muted="#8E97AB", accent="#FF9F43", answer="#2ED3A0",
        piece=["#5B8CFF", "#2ED3A0", "#2ED3A0", "#FF9F43"], piece_text="#0B0D12",
        piece_op=0.92, radius=0.12, gap=0.08, stroke=None, side_a="#5B8CFF", side_b="#FF9F43",
        box="pill"),
    "S02CleanWhite": dict(
        name="클린 화이트", bg=("grad", "#FFFFFF", "#EEF1F6"),
        font=SANS, ink="#111418", muted="#7A8291", accent="#0A84FF", answer="#0A84FF",
        piece=["#DCE9FF", "#DDF5EA", "#DDF5EA", "#FFE9D2"], piece_text="#111418",
        piece_op=1, radius=0.16, gap=0.1, stroke=("#111418", 0.0, 0), side_a="#0A84FF", side_b="#FF9500",
        box="underline", shadow=True),
    "S03Chalkboard": dict(
        name="칠판", bg=("grad", "#2F4A3C", "#1C2E24"),
        font=SERIF, ink="#F2F0E6", muted="#B9C2B5", accent="#FFE08A", answer="#FFE08A",
        piece=["#9CC9F5", "#B6E3A8", "#B6E3A8", "#F7B58A"], piece_text="#F2F0E6",
        piece_op=0.18, radius=0.0, gap=0.0, stroke=("#F2F0E6", 0.9, 3), side_a="#9CC9F5", side_b="#F7B58A",
        box="chalk", chalk=True),
    "S04Notebook": dict(
        name="노트 필기", bg=("solid", "#FBF8F1"), grid=("#9DB7D5", 0.35, 0.5, None),
        font=SANS, ink="#1F3A68", muted="#6B7A90", accent="#E0453A", answer="#E0453A",
        piece=["#BFD4F2", "#FFF3A6", "#FFF3A6", "#F9C5C0"], piece_text="#1F3A68",
        piece_op=0.9, radius=0.0, gap=0.0, stroke=("#1F3A68", 1, 2.5), side_a="#1F3A68", side_b="#E0453A",
        box="circle"),
    "S05Neon": dict(
        name="네온", bg=("grad", "#120B24", "#05040A"),
        font=SANS, ink="#FFFFFF", muted="#9A8FC0", accent="#FF3DCB", answer="#3DFFB5",
        piece=["#3DA9FF", "#3DFFB5", "#3DFFB5", "#FF3DCB"], piece_text="#FFFFFF",
        piece_op=0.08, radius=0.1, gap=0.12, stroke=("glow", 1, 3), side_a="#3DA9FF", side_b="#FF3DCB",
        box="glow", glow=True),
    "S06Pastel": dict(
        name="파스텔 키즈", bg=("grad", "#FFF6EC", "#FDE9E4", "diag"),
        font=SANS, ink="#4A3B52", muted="#9A8AA3", accent="#FF8FA3", answer="#7C6CF2",
        piece=["#A8C8FF", "#B8EBC8", "#B8EBC8", "#FFD3A8"], piece_text="#4A3B52",
        piece_op=1, radius=0.28, gap=0.14, stroke=("#4A3B52", 1, 3), side_a="#6E9BF0", side_b="#F0A060",
        box="bubble"),
    "S07Blueprint": dict(
        name="블루프린트", bg=("solid", "#1B4F8C"), grid=("#FFFFFF", 0.07, 0.25, 5, 0.16),
        font=SANS, ink="#FFFFFF", muted="#BBD3F0", accent="#FFD34D", answer="#FFD34D",
        piece=["#FFFFFF", "#FFFFFF", "#FFFFFF", "#FFFFFF"], piece_text="#FFFFFF",
        piece_op=0.06, radius=0.0, gap=0.0, stroke=("#FFFFFF", 0.95, 2), side_a="#FFFFFF", side_b="#FFFFFF",
        box="bracket", dims=True),
    "S08Editorial": dict(
        name="에디토리얼 세리프", bg=("solid", "#F4EFE6"),
        font=SERIF, ink="#1E1B16", muted="#857B6C", accent="#B5532F", answer="#B5532F",
        piece=["#C9D3C0", "#E7CFA9", "#E7CFA9", "#D9A08A"], piece_text="#1E1B16",
        piece_op=1, radius=0.0, gap=0.06, stroke=None, side_a="#1E1B16", side_b="#1E1B16",
        box="rule"),
    "S09PopBold": dict(
        name="팝 볼드", bg=("solid", "#FFD84D"),
        font=SANS, ink="#111111", muted="#3A3A3A", accent="#FF4F3A", answer="#111111",
        piece=["#3D7BFF", "#2BD07F", "#2BD07F", "#FF4F3A"], piece_text="#111111",
        piece_op=1, radius=0.06, gap=0.12, stroke=("#111111", 1, 5), side_a="#111111", side_b="#111111",
        box="brutal", offset_shadow=True),
    "S10Glass": dict(
        name="글래스 그라데이션", bg=("grad", "#6A5CFF", "#FF7AB8", "diag"),
        font=SANS, ink="#FFFFFF", muted="#F1E9FF", accent="#FFFFFF", answer="#FFFFFF",
        piece=["#FFFFFF", "#FFFFFF", "#FFFFFF", "#FFFFFF"], piece_text="#FFFFFF",
        piece_op=0.18, radius=0.18, gap=0.12, stroke=("#FFFFFF", 0.55, 1.5), side_a="#FFFFFF", side_b="#FFFFFF",
        box="glass"),
}


def make_scene(key):
    st = STYLES[key]

    def T(s, size, color=None, w="Bold"):
        color = color or st["ink"]
        if st["font"] == SANS:
            fam = SANS if w in ("Bold", "Regular") else f"{SANS} {w}"
            weight = BOLD if w == "Bold" else NORMAL
        else:
            fam = st["font"]
            weight = BOLD if w in ("Bold", "ExtraBold", "SemiBold") else NORMAL
        return Text(s, font=fam, font_size=size, color=color, weight=weight)

    class _S(Scene):
        def construct(self):
            bg = st["bg"]
            if bg[0] == "grad":
                mode = bg[3] if len(bg) > 3 else "radial"
                self.add(grad_img(hexrgb(bg[1]), hexrgb(bg[2]), "radial" if mode == "radial" else "diag"))
            else:
                self.camera.background_color = bg[1]
            if "grid" in st:
                g = st["grid"]
                self.add(grid_lines(g[2], g[0], g[1], 1, g[3], g[4] if len(g) > 4 else None))

            # 조각
            a, b = 2.5, 1.3
            sizes = [(a, a), (b, a), (a, b), (b, b)]
            offs = [(0, 0), (a, 0), (0, -a), (a, -a)]
            labs = ["a²", "ab", "ab", "b²"]
            gap, rad = st["gap"], st["radius"]
            pieces = VGroup()
            for (w, h), (dx, dy), col, lab in zip(sizes, offs, st["piece"], labs):
                ww, hh = w - gap, h - gap
                if rad > 0:
                    r = RoundedRectangle(corner_radius=rad, width=ww, height=hh)
                else:
                    r = Rectangle(width=ww, height=hh)
                r.set_fill(col, st["piece_op"]).set_stroke(width=0)
                r.move_to([dx + w / 2, dy - h / 2, 0])
                parts = VGroup()
                if st.get("offset_shadow"):
                    sh = r.copy().set_fill("#111111", 1).shift(RIGHT * 0.1 + DOWN * 0.1)
                    parts.add(sh)
                if st.get("shadow"):
                    sh = r.copy().set_fill("#1B2433", 0.10).shift(DOWN * 0.06)
                    parts.add(sh)
                parts.add(r)
                s = st["stroke"]
                if s:
                    if s[0] == "glow":
                        for wdt, op in [(18, 0.08), (10, 0.18), (5, 0.45), (2, 1)]:
                            parts.add(r.copy().set_fill(opacity=0).set_stroke(col, wdt, op))
                    elif s[2] > 0:
                        parts.add(r.copy().set_fill(opacity=0).set_stroke(s[0], s[2], s[1]))
                if st.get("chalk"):
                    # 분필 느낌: 약간 어긋난 두 번째 선
                    parts.add(r.copy().set_fill(opacity=0).set_stroke(st["ink"], 1.2, 0.35)
                              .shift(RIGHT * 0.03 + UP * 0.02).rotate(0.006))
                tcol = col if st.get("glow") else st["piece_text"]
                t = T(lab, 46, tcol, "ExtraBold").move_to(r)
                if st.get("glow"):
                    t = VGroup(T(lab, 46, col, "ExtraBold").move_to(r).set_opacity(0.35).scale(1.04), t)
                parts.add(t)
                pieces.add(parts)
            pieces.move_to(LEFT * 3.1 + DOWN * (0.55 if st.get("dims") else 0.25))

            # 변 라벨
            P = [p[-1] if not isinstance(p[-1], VGroup) else p[-1] for p in pieces]
            rects = []
            for p in pieces:
                cand = [m for m in p if isinstance(m, (Rectangle, RoundedRectangle))]
                rects.append(cand[-1] if st.get("offset_shadow") or st.get("shadow") else cand[0])
            side = VGroup()
            if st.get("dims"):
                for rr, lab, d in [(rects[0], "a", UP), (rects[1], "b", UP), (rects[0], "a", LEFT), (rects[2], "b", LEFT)]:
                    if d is UP:
                        y = rects[0].get_top()[1] + 0.35
                        l = DoubleArrow([rr.get_left()[0], y, 0], [rr.get_right()[0], y, 0], buff=0,
                                        stroke_width=2, tip_length=0.12, color=st["ink"])
                        side.add(l, T(lab, 28, st["ink"], "SemiBold").next_to(l, UP, 0.08))
                    else:
                        x = rects[0].get_left()[0] - 0.35
                        l = DoubleArrow([x, rr.get_top()[1], 0], [x, rr.get_bottom()[1], 0], buff=0,
                                        stroke_width=2, tip_length=0.12, color=st["ink"])
                        side.add(l, T(lab, 28, st["ink"], "SemiBold").next_to(l, LEFT, 0.08))
            else:
                side.add(T("a", 32, st["side_a"], "Bold").next_to(rects[0], UP, 0.22),
                         T("b", 32, st["side_b"], "Bold").next_to(rects[1], UP, 0.22),
                         T("a", 32, st["side_a"], "Bold").next_to(rects[0], LEFT, 0.22),
                         T("b", 32, st["side_b"], "Bold").next_to(rects[2], LEFT, 0.22))

            # 상단 라벨 + 공식
            kicker = T("EP 01  ·  중3 곱셈공식", 24, st["accent"], "SemiBold").to_corner(UL, buff=0.55)
            title = T("(a+b)²는 왜 a²+b²가 아닐까?", 40, st["ink"], "ExtraBold").next_to(kicker, DOWN, 0.18, aligned_edge=LEFT)
            lhs = T("(a+b)²", 56, st["ink"], "ExtraBold")
            mid = T("= a² + ab + ab + b²", 36, st["muted"], "Medium")
            res = T("= a² + 2ab + b²", 56, st["answer"], "ExtraBold")
            eq = VGroup(lhs, mid, res).arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to(RIGHT * 3.2 + DOWN * 0.3)

            box = st["box"]
            deco = VGroup()
            if box == "pill":
                deco = RoundedRectangle(corner_radius=0.2, width=res.width + 0.6, height=res.height + 0.45,
                                        fill_color=st["answer"], fill_opacity=0.12,
                                        stroke_color=st["answer"], stroke_width=2).move_to(res)
            elif box == "underline":
                deco = Line(res.get_corner(DL) + DOWN * 0.15, res.get_corner(DR) + DOWN * 0.15,
                            stroke_color=st["answer"], stroke_width=6)
            elif box == "chalk":
                e = Ellipse(width=res.width + 0.7, height=res.height + 0.6, stroke_color=st["answer"],
                            stroke_width=3).move_to(res)
                deco = VGroup(e, e.copy().rotate(0.05).scale(1.03).set_stroke(opacity=0.5))
            elif box == "circle":
                e = Ellipse(width=res.width + 1.0, height=res.height + 0.42, stroke_color=st["answer"],
                            stroke_width=3.5).move_to(res).rotate(-0.04)
                deco = e
            elif box == "glow":
                rr = RoundedRectangle(corner_radius=0.18, width=res.width + 0.6, height=res.height + 0.45).move_to(res)
                deco = VGroup(*[rr.copy().set_stroke(st["answer"], w_, o) for w_, o in
                                [(18, 0.07), (10, 0.15), (5, 0.4), (2, 1)]])
            elif box == "bubble":
                deco = RoundedRectangle(corner_radius=0.35, width=res.width + 0.7, height=res.height + 0.55,
                                        fill_color=st["answer"], fill_opacity=0.14, stroke_width=0).move_to(res)
            elif box == "bracket":
                l = res.get_left()[0] - 0.25; r_ = res.get_right()[0] + 0.25
                t_ = res.get_top()[1] + 0.2; b_ = res.get_bottom()[1] - 0.2
                c = st["answer"]
                deco = VGroup(*[Line(p, q, stroke_color=c, stroke_width=3) for p, q in [
                    ([l, t_, 0], [l + 0.3, t_, 0]), ([l, t_, 0], [l, b_, 0]), ([l, b_, 0], [l + 0.3, b_, 0]),
                    ([r_, t_, 0], [r_ - 0.3, t_, 0]), ([r_, t_, 0], [r_, b_, 0]), ([r_, b_, 0], [r_ - 0.3, b_, 0])]])
            elif box == "rule":
                deco = VGroup(Line(res.get_corner(UL) + UP * 0.18, res.get_corner(UR) + UP * 0.18,
                                   stroke_color=st["ink"], stroke_width=1.2),
                              Line(res.get_corner(DL) + DOWN * 0.18, res.get_corner(DR) + DOWN * 0.18,
                                   stroke_color=st["ink"], stroke_width=1.2))
            elif box == "brutal":
                rr = Rectangle(width=res.width + 0.6, height=res.height + 0.45, fill_color="#FFFFFF",
                               fill_opacity=1, stroke_color="#111111", stroke_width=5).move_to(res)
                sh = rr.copy().set_fill("#111111", 1).shift(RIGHT * 0.12 + DOWN * 0.12)
                deco = VGroup(sh, rr)
                self.add(deco)
                deco = VGroup()
            elif box == "glass":
                deco = RoundedRectangle(corner_radius=0.22, width=res.width + 0.6, height=res.height + 0.45,
                                        fill_color="#FFFFFF", fill_opacity=0.2, stroke_color="#FFFFFF",
                                        stroke_width=1.5, stroke_opacity=0.7).move_to(res)

            # 브랜드
            dot = Dot(radius=0.06, color=st["accent"])
            tg = VGroup(dot, T("외우지마 수학", 20, st["muted"], "SemiBold")).arrange(RIGHT, buff=0.12)
            tg.to_corner(DR, buff=0.35)

            self.add(pieces, side, kicker, title, deco, eq, tg)

    _S.__name__ = key
    return _S


for _k in STYLES:
    globals()[_k] = make_scene(_k)
