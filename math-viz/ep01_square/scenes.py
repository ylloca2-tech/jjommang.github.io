"""외우지마 수학 EP01: (a+b)²는 왜 a²+b²가 아닐까

렌더링:
    manim -qh scenes.py Ep01Full        # 전체 (1080p)
    manim -ql scenes.py S2Square        # 장면 하나만 미리보기 (480p)

장면 순서 (대본 구성과 1:1 대응)
    S1Hook      0:00  질문: (a+b)² = a²+b² ?
    S2Square    0:30  정사각형을 4조각으로 나누기
    S3Formula   2:30  조각 → 공식 a²+2ab+b²
    S4Example1  3:00  예제① 보여주기: (x+3)²
    S5Example2  3:45  예제② 같이 하기: (x+5)²
    S6Example3  4:30  예제③ 혼자 하기: (2x+1)²
    S7Outro     5:30  정리: 외우지 말고 정사각형을 그려라
"""

from manim import *

# ── 디자인 토큰 ──────────────────────────────────────────────
FONT = "Noto Sans CJK KR"
BG = "#14161C"
INK = "#ECEFF4"
MUTED = "#8B93A5"
A_COL = "#4FA9F0"   # a 조각 (파랑)
B_COL = "#F2A541"   # b 조각 (주황)
AB_COL = "#62C48E"  # ab 조각 (초록)
WRONG = "#EF5B5B"
OK_COL = "#62C48E"

config.background_color = BG


def T(s, size=40, color=INK, weight=NORMAL):
    return Text(s, font=FONT, font_size=size, color=color, weight=weight)


def build_square(a, b, a_lab, b_lab, piece_labs, unit=1.0, label_size=40):
    """한 변이 a+b인 정사각형을 4조각으로 만든다.

    piece_labs: (왼위, 오른위, 왼아래, 오른아래) 조각 안에 쓸 글자
    반환: dict(pieces=[4개 사각형], labels=[4개 글자], sides=VGroup(변 표시))
    """
    A, B = a * unit, b * unit
    cols = [A_COL, AB_COL, AB_COL, B_COL]
    sizes = [(A, A), (B, A), (A, B), (B, B)]  # (가로, 세로)
    # 왼쪽 위 꼭짓점을 원점으로 잡고 배치
    offsets = [(0, 0), (A, 0), (0, -A), (A, -A)]
    pieces, labels = [], []
    for (w, h), (dx, dy), c, lab in zip(sizes, offsets, cols, piece_labs):
        r = Rectangle(width=w, height=h, stroke_color=INK, stroke_width=3,
                      fill_color=c, fill_opacity=0.55)
        r.move_to([dx + w / 2, dy - h / 2, 0])
        t = T(lab, label_size, weight=BOLD).move_to(r)
        if t.width > w * 0.9:
            t.scale_to_fit_width(w * 0.85)
        pieces.append(r)
        labels.append(t)
    group = VGroup(*pieces, *labels)
    shift = -group.get_center()
    for m in pieces + labels:
        m.shift(shift)

    # 위쪽 변: a | b,  왼쪽 변: a / b
    tl = pieces[0].get_corner(UL)
    top_a = BraceBetweenPoints(tl, tl + RIGHT * A, UP, color=A_COL)
    top_b = BraceBetweenPoints(tl + RIGHT * A, tl + RIGHT * (A + B), UP, color=B_COL)
    left_a = BraceBetweenPoints(tl + DOWN * A, tl, LEFT, color=A_COL)
    left_b = BraceBetweenPoints(tl + DOWN * (A + B), tl + DOWN * A, LEFT, color=B_COL)
    sides = VGroup(
        top_a, T(a_lab, 36, A_COL).next_to(top_a, UP, 0.1),
        top_b, T(b_lab, 36, B_COL).next_to(top_b, UP, 0.1),
        left_a, T(a_lab, 36, A_COL).next_to(left_a, LEFT, 0.1),
        left_b, T(b_lab, 36, B_COL).next_to(left_b, LEFT, 0.1),
    )
    return dict(pieces=pieces, labels=labels, sides=sides)


def brand_tag():
    return T("외우지마 수학", 22, MUTED).to_corner(DR, buff=0.3)


# ── S1 질문 ──────────────────────────────────────────────────
class S1Hook(Scene):
    def construct(self):
        self.add(brand_tag())
        q = T("(a+b)²  =  a² + b²  ?", 64, weight=BOLD)
        self.play(Write(q), run_time=1.5)
        self.wait(0.8)
        sub = T("많은 학생이 이렇게 씁니다", 32, MUTED).next_to(q, DOWN, 0.6)
        self.play(FadeIn(sub, shift=UP * 0.2))
        self.wait(0.8)
        cross = Cross(q, stroke_color=WRONG, stroke_width=8)
        self.play(Create(cross))
        self.wait(0.6)
        why = T("왜 틀렸을까?  공식 말고, 그림으로 봅시다.", 36, B_COL)
        why.next_to(sub, DOWN, 0.6)
        self.play(FadeIn(why))
        self.wait(1.5)
        self.play(FadeOut(VGroup(q, sub, cross, why)))


# ── S2 정사각형 4조각 ────────────────────────────────────────
class S2Square(Scene):
    def construct(self):
        self.add(brand_tag())
        a, b = 2.6, 1.4

        # 1) 선분 a, b
        seg_a = Line(ORIGIN, RIGHT * a, color=A_COL, stroke_width=10)
        seg_b = Line(RIGHT * a, RIGHT * (a + b), color=B_COL, stroke_width=10)
        segs = VGroup(seg_a, seg_b).move_to(ORIGIN)
        la = T("a", 40, A_COL).next_to(seg_a, UP)
        lb = T("b", 40, B_COL).next_to(seg_b, UP)
        self.play(Create(seg_a), FadeIn(la))
        self.play(Create(seg_b), FadeIn(lb))
        cap = T("길이가 a+b인 막대", 32, MUTED).to_edge(UP)
        self.play(FadeIn(cap))
        self.wait(0.8)

        # 2) 제곱 = 정사각형
        cap2 = T("(a+b)² = 한 변이 a+b인 정사각형의 넓이", 32, MUTED).to_edge(UP)
        sq = build_square(a, b, "a", "b", ["a²", "ab", "ab", "b²"])
        outer = Square(side_length=a + b, stroke_color=INK, stroke_width=4)
        outer.move_to(VGroup(*sq["pieces"]))
        self.play(ReplacementTransform(cap, cap2),
                  FadeOut(VGroup(la, lb)),
                  segs.animate.move_to(outer.get_top()))
        self.play(ReplacementTransform(segs, outer), run_time=1.2)
        self.play(FadeIn(sq["sides"]))
        self.wait(0.6)

        # 3) 4조각으로 자르기
        cap3 = T("가로, 세로를 a와 b로 자르면…", 32, MUTED).to_edge(UP)
        self.play(ReplacementTransform(cap2, cap3))
        for p, l in zip(sq["pieces"], sq["labels"]):
            self.play(FadeIn(p), Write(l), run_time=0.7)
        self.remove(outer)
        self.wait(0.8)

        # 4) a²+b²만 하면 무엇이 빠지나
        cap4 = T("a² + b² 만 쓰면, 이 두 조각을 빠뜨린 것", 32, WRONG).to_edge(UP)
        self.play(ReplacementTransform(cap3, cap4))
        missing = VGroup(sq["pieces"][1], sq["pieces"][2])
        self.play(*[p.animate.set_fill(WRONG, 0.8) for p in missing],
                  Indicate(VGroup(sq["labels"][1], sq["labels"][2]), color=WRONG))
        self.wait(1.2)
        self.play(*[p.animate.set_fill(AB_COL, 0.55) for p in missing])
        self.wait(0.5)
        self.play(FadeOut(Group(*self.mobjects)), FadeIn(brand_tag()))


# ── S3 조각 → 공식 ───────────────────────────────────────────
class S3Formula(Scene):
    def construct(self):
        self.add(brand_tag())
        a, b = 2.2, 1.2
        sq = build_square(a, b, "a", "b", ["a²", "ab", "ab", "b²"])
        body = VGroup(*sq["pieces"], *sq["labels"], sq["sides"]).shift(LEFT * 3)
        self.add(body)
        self.wait(0.5)

        lhs = T("(a+b)²  =", 48, weight=BOLD).move_to(RIGHT * 2.6 + UP * 1.2)
        self.play(Write(lhs))
        terms = ["a²", "+", "ab", "+", "ab", "+", "b²"]
        row = VGroup(*[T(t, 48, weight=BOLD) for t in terms]).arrange(RIGHT, buff=0.25)
        row.next_to(lhs, DOWN, 0.6).align_to(lhs, LEFT)
        for i, idx in enumerate([0, 2, 4, 6]):
            src = sq["labels"][i].copy()
            if i > 0:
                self.play(FadeIn(row[idx - 1]), run_time=0.3)
            self.play(Transform(src, row[idx]), run_time=0.8)
        self.wait(0.6)

        final = T("= a² + 2ab + b²", 52, AB_COL, weight=BOLD)
        final.next_to(row, DOWN, 0.6).align_to(lhs, LEFT)
        self.play(Write(final))
        box = SurroundingRectangle(final, color=AB_COL, buff=0.2)
        self.play(Create(box))
        note = T("ab 조각이 2개라서 2ab", 30, MUTED).next_to(box, DOWN, 0.4)
        self.play(FadeIn(note))
        self.wait(2)
        self.play(FadeOut(Group(*self.mobjects)), FadeIn(brand_tag()))


# ── 예제 공통 ────────────────────────────────────────────────
def example_layout(scene, title, a, b, a_lab, b_lab, labs, answer, hide=(), pause=False):
    scene.add(brand_tag())
    head = T(title, 34, MUTED).to_edge(UP)
    scene.play(FadeIn(head))

    sq = build_square(a, b, a_lab, b_lab, labs, label_size=36)
    body = VGroup(*sq["pieces"], sq["sides"]).shift(LEFT * 3 + DOWN * 0.3)
    for l in sq["labels"]:
        l.shift(LEFT * 3 + DOWN * 0.3)
    scene.play(*[FadeIn(p) for p in sq["pieces"]], FadeIn(sq["sides"]))

    qmarks = []
    for i, l in enumerate(sq["labels"]):
        if i in hide or pause:
            q = T("?", 44, INK, weight=BOLD).move_to(l)
            qmarks.append((q, l))
            scene.play(FadeIn(q), run_time=0.3)
        else:
            scene.play(Write(l), run_time=0.6)

    if pause:
        tip = T("⏸  영상을 멈추고 그려보세요", 36, B_COL).to_edge(DOWN, buff=0.6)
        scene.play(FadeIn(tip, shift=UP * 0.2))
        timer = T("3", 60, B_COL, weight=BOLD).next_to(tip, UP, 0.3).shift(RIGHT * 3.2)
        scene.play(FadeIn(timer))
        for n in ["2", "1"]:
            scene.wait(0.8)
            scene.play(Transform(timer, T(n, 60, B_COL, weight=BOLD).move_to(timer)), run_time=0.2)
        scene.wait(0.8)
        scene.play(FadeOut(tip), FadeOut(timer))
    elif qmarks:
        ask = T("가운데 두 조각의 넓이는?", 34, B_COL).to_edge(DOWN, buff=0.6)
        scene.play(FadeIn(ask))
        scene.wait(2.5)
        scene.play(FadeOut(ask))

    for q, l in qmarks:
        scene.play(ReplacementTransform(q, l), run_time=0.5)

    ans = VGroup(*[T(s, 46, weight=BOLD) for s in answer]).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
    ans[-1].set_color(AB_COL)
    ans.move_to(RIGHT * 3)
    for line in ans:
        scene.play(Write(line), run_time=0.8)
    scene.play(Create(SurroundingRectangle(ans[-1], color=AB_COL, buff=0.15)))
    scene.wait(2)
    scene.play(FadeOut(Group(*scene.mobjects)), FadeIn(brand_tag()))


class S4Example1(Scene):
    def construct(self):
        example_layout(self, "예제 ①  (x+3)²", 2.6, 1.5, "x", "3",
                       ["x²", "3x", "3x", "9"],
                       ["(x+3)²", "= x² + 3x + 3x + 9", "= x² + 6x + 9"])


class S5Example2(Scene):
    def construct(self):
        example_layout(self, "예제 ②  (x+5)²  같이 풀어봐요", 2.4, 1.8, "x", "5",
                       ["x²", "5x", "5x", "25"],
                       ["(x+5)²", "= x² + 5x + 5x + 25", "= x² + 10x + 25"],
                       hide=(1, 2))


class S6Example3(Scene):
    def construct(self):
        example_layout(self, "예제 ③  (2x+1)²  혼자 풀어봐요", 3.0, 1.0, "2x", "1",
                       ["4x²", "2x", "2x", "1"],
                       ["(2x+1)²", "= 4x² + 2x + 2x + 1", "= 4x² + 4x + 1"],
                       pause=True)


# ── S7 정리 ──────────────────────────────────────────────────
class S7Outro(Scene):
    def construct(self):
        sq = build_square(1.6, 0.9, "a", "b", ["a²", "ab", "ab", "b²"], label_size=28)
        small = VGroup(*sq["pieces"], *sq["labels"]).shift(UP * 1.2)
        self.play(FadeIn(small))
        line1 = T("공식이 헷갈리면?", 40, MUTED).next_to(small, DOWN, 0.6)
        line2 = T("외우지 말고, 정사각형을 그리세요.", 48, INK, weight=BOLD).next_to(line1, DOWN, 0.3)
        self.play(FadeIn(line1))
        self.play(Write(line2))
        self.wait(1.2)
        logo = T("외우지마 수학", 64, B_COL, weight=BOLD)
        self.play(FadeOut(VGroup(small, line1, line2)), FadeIn(logo, scale=1.1))
        self.wait(1.5)


# ── 전체 이어붙이기 ──────────────────────────────────────────
class Ep01Full(Scene):
    def construct(self):
        for S in [S1Hook, S2Square, S3Formula, S4Example1, S5Example2, S6Example3, S7Outro]:
            S.construct(self)
            self.clear()
