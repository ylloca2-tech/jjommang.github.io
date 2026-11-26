"""외우지마 수학 EP01: (a+b)²는 왜 a²+b²가 아닐까  (스타일: 미드나잇 모던)

렌더링:
    manim -qh scenes.py Ep01Full        # 전체 (1080p)
    manim -ql scenes.py S2Square        # 장면 하나만 미리보기 (480p)

장면 순서 (PLAN.md 구성표와 1:1)
    S1Hook      질문: (a+b)² = a²+b² ?
    S2Square    정사각형을 4조각으로 나누기
    S3Formula   조각 → 공식 a²+2ab+b²
    S4Example1  예제① 보여주기: (x+3)²
    S5Example2  예제② 같이 하기: (x+5)²
    S6Example3  예제③ 혼자 하기: (2x+1)²
    S7Outro     정리
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from theme import *

COLS = [BLUE, GREEN, GREEN, ORANGE]   # a², ab, ab, b²


def build_square(a, b, a_lab, b_lab, labs, label_size=44):
    """한 변이 a+b인 정사각형을 둥근 색 블록 4개로. 반환: pieces(4), sides(변 글자)"""
    sizes = [(a, a), (b, a), (a, b), (b, b)]
    offs = [(0, 0), (a, 0), (0, -a), (a, -a)]
    pieces = VGroup()
    for (w, h), (dx, dy), c, lab in zip(sizes, offs, COLS, labs):
        p = block(w, h, c, lab, label_size)
        p.move_to([dx + w / 2, dy - h / 2, 0])
        pieces.add(p)
    pieces.move_to(ORIGIN)
    sides = VGroup(
        T(a_lab, 34, BLUE).next_to(pieces[0], UP, 0.22),
        T(b_lab, 34, ORANGE).next_to(pieces[1], UP, 0.22),
        T(a_lab, 34, BLUE).next_to(pieces[0], LEFT, 0.22),
        T(b_lab, 34, ORANGE).next_to(pieces[2], LEFT, 0.22),
    )
    return pieces, sides


class Base(Scene):
    def setup_bg(self):
        self.add(bg(), brand_tag())

    def say(self, text, step=None, old=None, accent=ORANGE):
        c = caption(text, step, accent=accent)
        if old is None:
            self.play(FadeIn(c, shift=UP * 0.15), run_time=0.5)
        else:
            self.play(FadeOut(old, shift=DOWN * 0.15), FadeIn(c, shift=UP * 0.15), run_time=0.5)
        return c

    def clear_all(self):
        keep = [m for m in self.mobjects if isinstance(m, ImageMobject)]
        rest = [m for m in self.mobjects if m not in keep]
        self.play(*[FadeOut(m) for m in rest], run_time=0.6)
        self.add(brand_tag())


# ── S1 질문 ──────────────────────────────────────────────────
class S1Hook(Base):
    def construct(self):
        self.setup_bg()
        k = kicker("EP 01  ·  중3 곱셈공식")
        q = T("(a+b)² = a² + b²", 96, INK, "ExtraBold")
        sub = T("많은 학생이 이렇게 씁니다. 정말 맞을까요?", 32, MUTED, "Medium")
        VGroup(k, q, sub).arrange(DOWN, buff=0.45)
        self.play(FadeIn(k, shift=DOWN * 0.1))
        self.play(Write(q), run_time=1.4)
        self.play(FadeIn(sub))
        self.wait(0.6)
        strike = Line(q.get_left() + LEFT * 0.15, q.get_right() + RIGHT * 0.15,
                      stroke_color=RED, stroke_width=10)
        self.play(Create(strike), run_time=0.5)
        why = T("공식 말고, 그림으로 확인해봅시다.", 34, ORANGE, "Bold").move_to(sub)
        self.play(FadeOut(sub, shift=UP * 0.1), FadeIn(why, shift=UP * 0.1))
        self.wait(1.5)
        self.clear_all()


# ── S2 정사각형 4조각 ────────────────────────────────────────
class S2Square(Base):
    def construct(self):
        self.setup_bg()
        a, b = 2.6, 1.4

        # 1) 막대 a, b
        seg_a = RoundedRectangle(corner_radius=0.06, width=a - 0.06, height=0.16,
                                 fill_color=BLUE, fill_opacity=1, stroke_width=0)
        seg_b = RoundedRectangle(corner_radius=0.06, width=b - 0.06, height=0.16,
                                 fill_color=ORANGE, fill_opacity=1, stroke_width=0)
        bar = VGroup(seg_a, seg_b).arrange(RIGHT, buff=0.06).move_to(UP * 0.3)
        la = T("a", 40, BLUE).next_to(seg_a, UP, 0.25)
        lb = T("b", 40, ORANGE).next_to(seg_b, UP, 0.25)
        c = self.say("길이가 a + b 인 막대가 있어요", "STEP 1")
        self.play(GrowFromEdge(seg_a, LEFT), FadeIn(la))
        self.play(GrowFromEdge(seg_b, LEFT), FadeIn(lb))
        self.wait(0.8)

        # 2) 제곱 = 정사각형
        c = self.say("(a+b)² 은 한 변이 a + b 인 정사각형의 넓이", "STEP 2", old=c)
        pieces, sides = build_square(a, b, "a", "b", ["a²", "ab", "ab", "b²"])
        VGroup(pieces, sides).shift(UP * 0.35)
        outline = RoundedRectangle(corner_radius=0.14, width=a + b - 0.02, height=a + b - 0.02,
                                   stroke_color=INK, stroke_width=3).move_to(pieces)
        self.play(FadeOut(VGroup(la, lb)), bar.animate.move_to(outline.get_top()), run_time=0.8)
        self.play(ReplacementTransform(bar, outline), run_time=1.0)
        self.play(FadeIn(sides))
        self.wait(0.5)

        # 3) 4조각
        c = self.say("가로와 세로를 a 와 b 로 나누면…", "STEP 3", old=c)
        for p in pieces:
            self.play(FadeIn(p, scale=0.9), run_time=0.55)
        self.play(FadeOut(outline), run_time=0.3)
        self.wait(0.8)

        # 4) a²+b² 만 쓰면?
        c = self.say("a² + b² 만 쓰면, 이 두 조각을 빠뜨린 거예요", old=c, accent=RED)
        ab = VGroup(pieces[1], pieces[2])
        self.play(*[p[0].animate.set_fill(RED) for p in ab], run_time=0.5)
        self.play(*[Wiggle(p, scale_value=1.06) for p in ab], run_time=1.0)
        self.wait(1.0)
        self.play(*[p[0].animate.set_fill(GREEN) for p in ab], run_time=0.5)
        self.wait(0.4)
        self.clear_all()


# ── S3 조각 → 공식 ───────────────────────────────────────────
class S3Formula(Base):
    def construct(self):
        self.setup_bg()
        pieces, sides = build_square(2.3, 1.25, "a", "b", ["a²", "ab", "ab", "b²"])
        VGroup(pieces, sides).move_to(LEFT * 3.2 + DOWN * 0.2)
        self.add(pieces, sides)
        c = self.say("조각을 그대로 식으로 옮겨볼게요", "STEP 4")

        lhs = T("(a+b)²", 60, INK, "ExtraBold")
        terms = ["a²", "+", "ab", "+", "ab", "+", "b²"]
        row = VGroup(*[T(t, 40, MUTED, "Medium") for t in terms]).arrange(RIGHT, buff=0.18)
        eq_row = VGroup(T("=", 40, MUTED, "Medium"), row).arrange(RIGHT, buff=0.18)
        res = T("= a² + 2ab + b²", 60, GREEN, "ExtraBold")
        block_eq = VGroup(lhs, eq_row, res).arrange(DOWN, aligned_edge=LEFT, buff=0.38)
        block_eq.move_to(RIGHT * 3.0 + DOWN * 0.2)

        self.play(Write(lhs))
        self.play(FadeIn(eq_row[0]), run_time=0.3)
        for i, idx in enumerate([0, 2, 4, 6]):
            src = pieces[i][2].copy()
            if i > 0:
                self.play(FadeIn(row[idx - 1]), run_time=0.25)
            self.play(pieces[i].animate.scale(1.07), rate_func=there_and_back, run_time=0.4)
            self.play(Transform(src, row[idx]), run_time=0.7)
            self.remove(src); self.add(row[idx])
        self.wait(0.4)
        c = self.say("ab 조각이 두 개니까 2ab", old=c, accent=GREEN)
        self.play(Write(res), run_time=1.0)
        self.play(Create(answer_pill(res)), run_time=0.6)
        self.wait(2)
        self.clear_all()


# ── 예제 공통 ────────────────────────────────────────────────
def example(scene, tag, title, a, b, a_lab, b_lab, labs, lines, hide=(), pause=False):
    scene.setup_bg()
    k = kicker(tag).to_corner(UL, buff=0.55)
    ttl = T(title, 40, INK, "ExtraBold").next_to(k, DOWN, 0.15, aligned_edge=LEFT)
    scene.play(FadeIn(k), FadeIn(ttl, shift=DOWN * 0.1))

    pieces, sides = build_square(a, b, a_lab, b_lab, labs, 40)
    VGroup(pieces, sides).move_to(LEFT * 3.1 + DOWN * 0.45)
    scene.play(FadeIn(sides))

    qs = []
    for i, p in enumerate(pieces):
        if pause or i in hide:
            p_q = block(*[p[0].width + 0.08, p[0].height + 0.08], COLS[i], "?", 44).move_to(p)
            p_q[0].set_fill(opacity=0.35)
            qs.append((p_q, p))
            scene.play(FadeIn(p_q, scale=0.9), run_time=0.35)
        else:
            scene.play(FadeIn(p, scale=0.9), run_time=0.45)

    if pause:
        c = caption("영상을 멈추고 직접 그려보세요", "PAUSE", accent=ORANGE)
        scene.play(FadeIn(c, shift=UP * 0.15))
        num = T("3", 72, ORANGE, "Black").next_to(c, UP, 0.35)
        scene.play(FadeIn(num))
        for n in ["2", "1"]:
            scene.wait(0.7)
            scene.play(Transform(num, T(n, 72, ORANGE, "Black").move_to(num)), run_time=0.2)
        scene.wait(0.7)
        scene.play(FadeOut(c), FadeOut(num))
    elif qs:
        c = caption("가운데 두 조각의 넓이는 얼마일까요?", "같이 풀기", accent=BLUE)
        scene.play(FadeIn(c, shift=UP * 0.15))
        scene.wait(2.5)
        scene.play(FadeOut(c))

    for p_q, p in qs:
        scene.play(FadeOut(p_q), FadeIn(p), run_time=0.45)

    eq = VGroup(*[T(s, 44 if i == 0 else 36, INK if i == 0 else MUTED, "ExtraBold" if i == 0 else "Medium")
                  for i, s in enumerate(lines[:-1])])
    res = T(lines[-1], 50, GREEN, "ExtraBold")
    eq.add(res)
    eq.arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(RIGHT * 3.1 + DOWN * 0.45)
    for line in eq:
        scene.play(Write(line), run_time=0.8)
    scene.play(Create(answer_pill(res)), run_time=0.6)
    scene.wait(2)
    scene.clear_all()


class S4Example1(Base):
    def construct(self):
        example(self, "예제 ①  ·  보여주기", "(x+3)²", 2.6, 1.5, "x", "3",
                ["x²", "3x", "3x", "9"],
                ["(x+3)²", "= x² + 3x + 3x + 9", "= x² + 6x + 9"])


class S5Example2(Base):
    def construct(self):
        example(self, "예제 ②  ·  같이 풀기", "(x+5)²", 2.4, 1.8, "x", "5",
                ["x²", "5x", "5x", "25"],
                ["(x+5)²", "= x² + 5x + 5x + 25", "= x² + 10x + 25"], hide=(1, 2))


class S6Example3(Base):
    def construct(self):
        example(self, "예제 ③  ·  혼자 풀기", "(2x+1)²", 3.0, 1.05, "2x", "1",
                ["4x²", "2x", "2x", "1"],
                ["(2x+1)²", "= 4x² + 2x + 2x + 1", "= 4x² + 4x + 1"], pause=True)


# ── S7 정리 ──────────────────────────────────────────────────
class S7Outro(Base):
    def construct(self):
        self.setup_bg()
        pieces, _ = build_square(1.5, 0.85, "a", "b", ["a²", "ab", "ab", "b²"], 28)
        pieces.move_to(UP * 1.4)
        self.play(FadeIn(pieces, scale=0.9))
        l1 = T("공식이 헷갈리면?", 36, MUTED, "Medium")
        l2 = T("외우지 말고, 정사각형을 그리세요.", 54, INK, "ExtraBold")
        VGroup(l1, l2).arrange(DOWN, buff=0.3).next_to(pieces, DOWN, 0.6)
        self.play(FadeIn(l1))
        self.play(Write(l2), run_time=1.2)
        self.wait(1.2)
        dot = Dot(radius=0.14, color=ORANGE)
        logo = VGroup(dot, T("외우지마 수학", 72, INK, "Black")).arrange(RIGHT, buff=0.25)
        self.play(FadeOut(VGroup(pieces, l1, l2)), FadeIn(logo, scale=1.08))
        self.wait(1.5)


# ── 전체 이어붙이기 ──────────────────────────────────────────
class Ep01Full(Base):
    def construct(self):
        for Sc in [S1Hook, S2Square, S3Formula, S4Example1, S5Example2, S6Example3, S7Outro]:
            Sc.construct(self)
            self.clear()
