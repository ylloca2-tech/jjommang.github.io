"""외우지마 수학 EP02: 뿔의 부피는 왜 1/3일까 (3D)

렌더링:
    manim -qh scenes.py Ep02Full        # 전체 (1080p)
    manim -ql scenes.py S2CubeSplit     # 장면 하나만 미리보기 (480p)

장면 순서
    S1Hook        질문: 뿔의 부피 = 1/3 × 밑넓이 × 높이, 왜 1/3?
    S2CubeSplit   정육면체 하나를 똑같은 사각뿔 3개로 나누기 (3D 핵심)
    S3Formula     뿔 3개 = 기둥 1개 → 공식
    S4ConePour    원뿔로 원기둥에 물 붓기: 세 번이면 가득 (3D)
    S5Examples    예제① 보여주기 / 예제② 혼자 풀기
    S6Outro       정리
"""

from manim import *

# ── 디자인 토큰 (EP01과 동일) ────────────────────────────────
FONT = "Noto Sans CJK KR"
BG = "#14161C"
INK = "#ECEFF4"
MUTED = "#8B93A5"
C1 = "#4FA9F0"   # 파랑
C2 = "#F2A541"   # 주황
C3 = "#62C48E"   # 초록
WATER = "#4FA9F0"
WRONG = "#EF5B5B"

config.background_color = BG

S = 3.0          # 정육면체 한 변
H = S / 2


def T(s, size=40, color=INK, weight=NORMAL):
    return Text(s, font=FONT, font_size=size, color=color, weight=weight)


def brand_tag():
    return T("외우지마 수학", 22, MUTED).to_corner(DR, buff=0.3)


def pyramid(base_pts, apex, color, opacity=0.75):
    """사각형 밑면 + 꼭짓점으로 사각뿔을 만든다."""
    faces = [Polygon(*base_pts)]
    for i in range(4):
        faces.append(Polygon(base_pts[i], base_pts[(i + 1) % 4], apex))
    g = VGroup(*faces)
    g.set_fill(color, opacity).set_stroke(INK, 2)
    return g


def three_pyramids():
    """정육면체(중심 원점, 한 변 S)를 꼭짓점 P=(H,H,H)를 공유하는 사각뿔 3개로 나눈다.

    각 뿔의 밑면은 P의 반대편 면(x=-H, y=-H, z=-H)이고, 높이는 S.
    """
    P = np.array([H, H, H])
    v = lambda x, y, z: np.array([x, y, z], dtype=float)
    base_x = [v(-H, -H, -H), v(-H, H, -H), v(-H, H, H), v(-H, -H, H)]
    base_y = [v(-H, -H, -H), v(H, -H, -H), v(H, -H, H), v(-H, -H, H)]
    base_z = [v(-H, -H, -H), v(H, -H, -H), v(H, H, -H), v(-H, H, -H)]
    pyrs = [pyramid(base_x, P, C1), pyramid(base_y, P, C2), pyramid(base_z, P, C3)]
    dirs = [LEFT, DOWN, IN]   # 각 뿔을 밑면 바깥쪽으로 밀어낼 방향
    return P, pyrs, dirs


class Base3D(ThreeDScene):
    def cap(self, text, color=MUTED, size=34, old=None):
        """화면 위쪽 고정 자막."""
        t = T(text, size, color).to_edge(UP, buff=0.4)
        self.add_fixed_in_frame_mobjects(t)
        if old is None:
            self.play(FadeIn(t))
        else:
            self.remove(t)
            self.play(FadeOut(old), FadeIn(t))
        return t

    def tag(self):
        b = brand_tag()
        self.add_fixed_in_frame_mobjects(b)
        return b

    def flat(self):
        self.stop_ambient_camera_rotation()
        self.set_camera_orientation(phi=0, theta=-90 * DEGREES, zoom=1)


# ── S1 질문 ──────────────────────────────────────────────────
class S1Hook(Base3D):
    def construct(self):
        self.flat()
        self.tag()
        f = T("뿔의 부피 = 1/3 × 밑넓이 × 높이", 54, weight=BOLD)
        self.play(Write(f), run_time=1.5)
        self.wait(0.6)
        third = f[5:8]   # "1/3" (공백 제외 인덱스)
        self.play(Indicate(third, color=C2, scale_factor=1.3))
        q = T("그런데… 왜 하필 1/3일까?", 40, C2).next_to(f, DOWN, 0.7)
        self.play(FadeIn(q, shift=UP * 0.2))
        self.wait(0.8)
        sub = T("외우지 말고, 직접 잘라봅시다.", 34, MUTED).next_to(q, DOWN, 0.5)
        self.play(FadeIn(sub))
        self.wait(1.2)
        self.play(FadeOut(VGroup(f, q, sub)))


# ── S2 정육면체 → 사각뿔 3개 ────────────────────────────────
class S2CubeSplit(Base3D):
    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=-50 * DEGREES, zoom=0.7)
        self.tag()

        cube = Cube(side_length=S, fill_color=MUTED, fill_opacity=0.25,
                    stroke_color=INK, stroke_width=2)
        c = self.cap("정육면체 하나가 있습니다")
        self.play(Create(cube), run_time=1.5)
        self.begin_ambient_camera_rotation(rate=0.18)
        self.wait(2)

        P, pyrs, dirs = three_pyramids()
        dot = Dot3D(P, radius=0.12, color=WRONG)
        c = self.cap("꼭짓점 하나를 골라서", old=c)
        self.play(FadeIn(dot, scale=2))
        self.wait(1)

        c = self.cap("그 꼭짓점과 반대편 면들을 이으면…", old=c)
        self.play(cube.animate.set_fill(opacity=0.05))
        for p in pyrs:
            self.play(FadeIn(p), run_time=1.0)
        self.play(FadeOut(cube))
        self.wait(1)

        c = self.cap("사각뿔 3개로 나뉩니다", C2, old=c)
        self.play(*[p.animate.shift(d * 2.0) for p, d in zip(pyrs, dirs)],
                  dot.animate.set_opacity(0), run_time=2)
        self.wait(3)

        # 세 뿔이 똑같다는 걸 강조: 하나씩 반짝
        c = self.cap("세 뿔은 모양도 크기도 똑같아요", old=c)
        for p in pyrs:
            self.play(p.animate.set_fill(opacity=1), run_time=0.4)
            self.play(p.animate.set_fill(opacity=0.75), run_time=0.4)
        self.wait(1)

        c = self.cap("밑면은 정육면체의 한 면, 높이는 정육면체의 한 변", old=c, size=30)
        base = pyrs[2][0]   # 초록 뿔의 밑면
        self.play(base.animate.set_fill(C2, 1), run_time=0.8)
        apex = P + dirs[2] * 2.0
        foot = np.array([H, H, -H]) + dirs[2] * 2.0
        h_line = DashedLine(apex, foot, color=WRONG, stroke_width=6)
        self.play(Create(h_line), run_time=1)
        self.wait(2.5)
        self.play(FadeOut(h_line), base.animate.set_fill(C3, 0.75))

        c = self.cap("다시 합치면 → 원래 정육면체", old=c)
        self.play(*[p.animate.shift(-d * 2.0) for p, d in zip(pyrs, dirs)], run_time=2)
        self.wait(2)
        self.stop_ambient_camera_rotation()
        self.play(FadeOut(VGroup(*pyrs)), FadeOut(c))
        self.remove(dot)


# ── S3 공식 연결 ─────────────────────────────────────────────
class S3Formula(Base3D):
    def construct(self):
        self.flat()
        self.tag()
        l1 = T("뿔 3개  =  정육면체 1개", 50, weight=BOLD)
        l2 = T("뿔 1개  =  정육면체의 1/3", 50, weight=BOLD)
        l3 = T("= 1/3 × 밑넓이 × 높이", 54, C3, weight=BOLD)
        g = VGroup(l1, l2, l3).arrange(DOWN, buff=0.6)
        for l in g:
            self.play(Write(l), run_time=1.2)
            self.wait(0.6)
        box = SurroundingRectangle(l3, color=C3, buff=0.2)
        self.play(Create(box))
        note = T("정육면체 부피 = 밑넓이 × 높이 이니까", 30, MUTED).next_to(box, DOWN, 0.4)
        self.play(FadeIn(note))
        self.wait(2)
        self.play(FadeOut(VGroup(g, box, note)))


# ── S4 원뿔 → 원기둥 물 붓기 ────────────────────────────────
class S4ConePour(Base3D):
    def construct(self):
        self.set_camera_orientation(phi=70 * DEGREES, theta=-80 * DEGREES, zoom=0.85)
        self.tag()
        c = self.cap("모든 뿔이 그럴까?  원뿔로 확인해봐요")

        r, h = 1.3, 3.0
        cyl_pos = RIGHT * 2.0
        cone_pos = LEFT * 2.4

        cyl = Cylinder(radius=r, height=h, fill_color=INK, fill_opacity=0.08,
                       checkerboard_colors=False, stroke_color=INK, stroke_width=0.6,
                       resolution=(8, 32)).move_to(cyl_pos + OUT * h / 2)
        cone = Cone(base_radius=r, height=h, direction=IN, fill_color=C2, fill_opacity=0.8,
                    checkerboard_colors=False, stroke_width=0.4, stroke_color=C2,
                    resolution=(8, 32), show_base=True)
        # direction=IN: 꼭짓점이 원점, 밑면이 위(+z)쪽 → 뒤집힌 원뿔(물 담는 고깔)
        cone.move_to(cone_pos + OUT * h / 2)

        self.play(Create(cyl), FadeIn(cone), run_time=1.5)
        c = self.cap("밑면과 높이가 같은 원뿔과 원기둥", old=c)
        self.wait(1.5)

        water = None
        for i in range(1, 4):
            c = self.cap(f"원뿔로 {i}번 부으면…", C2, old=c)
            self.play(cone.animate.shift(RIGHT * 2.2 + OUT * 1.2).rotate(
                -100 * DEGREES, axis=UP), run_time=0.9)
            lvl = h * i / 3
            new_w = Cylinder(radius=r * 0.98, height=lvl, fill_color=WATER, fill_opacity=0.75,
                             checkerboard_colors=False, stroke_width=0,
                             resolution=(4, 32)).move_to(cyl_pos + OUT * lvl / 2)
            if water is None:
                self.play(FadeIn(new_w), run_time=1)
            else:
                self.play(ReplacementTransform(water, new_w), run_time=1)
            water = new_w
            self.play(cone.animate.rotate(100 * DEGREES, axis=UP).shift(
                -(RIGHT * 2.2 + OUT * 1.2)), run_time=0.9)
            self.wait(0.4)

        c = self.cap("딱 3번에 가득!  원뿔 = 원기둥의 1/3", C3, old=c)
        self.begin_ambient_camera_rotation(rate=0.15)
        self.wait(3)
        self.stop_ambient_camera_rotation()
        self.play(FadeOut(VGroup(cyl, cone, water)), FadeOut(c))


# ── S5 예제 ──────────────────────────────────────────────────
class S5Examples(Base3D):
    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=-88 * DEGREES, zoom=0.8)
        self.tag()

        # 예제 ① 사각뿔: 밑면 6×6, 높이 5
        c = self.cap("예제 ①  밑면이 6×6, 높이가 5인 사각뿔")
        a, hh = 2.4, 2.0   # 화면용 크기 (6:5 비율)
        base = [np.array(p, float) for p in
                [(-a/2, -a/2, 0), (a/2, -a/2, 0), (a/2, a/2, 0), (-a/2, a/2, 0)]]
        pyr = pyramid(base, np.array([0, 0, hh]), C1).shift(LEFT * 3.6)
        box = Prism(dimensions=[a, a, hh], fill_color=INK, fill_opacity=0.06,
                    stroke_color=MUTED, stroke_width=1).move_to(LEFT * 3.6 + OUT * hh / 2)
        self.play(FadeIn(pyr), run_time=1)
        self.play(Create(box), run_time=1)
        sol = VGroup(
            T("같은 밑면·높이의 기둥 = 6 × 6 × 5 = 180", 32),
            T("뿔은 그 1/3", 32, MUTED),
            T("= 180 ÷ 3 = 60", 42, C3, weight=BOLD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT, buff=0.6).shift(DOWN * 0.3)
        self.add_fixed_in_frame_mobjects(sol)
        self.remove(sol)
        for s in sol:
            self.play(FadeIn(s), run_time=0.8)
            self.wait(0.5)
        self.wait(1.5)
        self.play(FadeOut(VGroup(pyr, box, sol)))

        # 예제 ② 원뿔: 반지름 3, 높이 4 (혼자 풀기)
        c = self.cap("예제 ②  반지름 3, 높이 4인 원뿔  혼자 풀어봐요", old=c)
        r, h = 1.5, 2.0
        cone = Cone(base_radius=r, height=h, direction=OUT, fill_color=C2, fill_opacity=0.8,
                    checkerboard_colors=False, stroke_width=0.4, stroke_color=C2,
                    resolution=(8, 32), show_base=True).move_to(LEFT * 3.6 + OUT * h / 2)
        cyl = Cylinder(radius=r, height=h, fill_color=INK, fill_opacity=0.06,
                       checkerboard_colors=False, stroke_color=MUTED, stroke_width=0.5,
                       resolution=(6, 32)).move_to(LEFT * 3.6 + OUT * h / 2)
        self.play(FadeIn(cone), Create(cyl), run_time=1.2)

        tip = T("⏸  영상을 멈추고 풀어보세요", 36, C2).to_edge(DOWN, buff=0.8)
        self.add_fixed_in_frame_mobjects(tip)
        self.remove(tip)
        self.play(FadeIn(tip))
        self.begin_ambient_camera_rotation(rate=0.2)
        self.wait(3)
        self.stop_ambient_camera_rotation()
        self.play(FadeOut(tip))

        sol2 = VGroup(
            T("원기둥 = π × 3² × 4 = 36π", 32),
            T("원뿔은 그 1/3", 32, MUTED),
            T("= 12π", 46, C3, weight=BOLD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT, buff=0.8).shift(DOWN * 0.3)
        self.add_fixed_in_frame_mobjects(sol2)
        self.remove(sol2)
        for s in sol2:
            self.play(FadeIn(s), run_time=0.8)
            self.wait(0.5)
        self.wait(2)
        self.play(FadeOut(VGroup(cone, cyl, sol2)), FadeOut(c))


# ── S6 정리 ──────────────────────────────────────────────────
class S6Outro(Base3D):
    def construct(self):
        self.flat()
        l1 = T("1/3이 헷갈리면?", 40, MUTED)
        l2 = T("외우지 말고, 정육면체를 3개로 잘라보세요.", 44, INK, weight=BOLD)
        g = VGroup(l1, l2).arrange(DOWN, buff=0.4)
        self.play(FadeIn(l1))
        self.play(Write(l2))
        self.wait(1.5)
        logo = T("외우지마 수학", 64, C2, weight=BOLD)
        self.play(FadeOut(g), FadeIn(logo, scale=1.1))
        self.wait(1.5)


# ── 전체 이어붙이기 ──────────────────────────────────────────
class Ep02Full(Base3D):
    def construct(self):
        for Sc in [S1Hook, S2CubeSplit, S3Formula, S4ConePour, S5Examples, S6Outro]:
            Sc.construct(self)
            self.clear()
            self.stop_ambient_camera_rotation()
