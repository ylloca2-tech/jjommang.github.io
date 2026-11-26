"""외우지마 수학 EP02: 뿔의 부피는 왜 1/3일까 (3D)

렌더링:
    manim -qh scenes.py Ep02Full        # 전체 (1080p)
    manim -ql scenes.py S2CubeSplit     # 장면 하나만 미리보기 (480p)

장면 순서
    S1Hook        질문: 뿔의 부피 = 1/3 × 밑넓이 × 높이, 왜 1/3?
    S2CubeSplit   정육면체 하나를 똑같은 사각뿔 3개로 나누기 (3D 핵심)
    S3Formula     뿔 3개 = 기둥 1개 → 공식
    S4ConePour    유리 원뿔로 유리 원기둥에 물 붓기: 세 번이면 가득 (3D)
    S5Examples    예제① 보여주기 / 예제② 혼자 풀기
    S6Outro       정리
"""

from manim import *

# ── 디자인 토큰 ──────────────────────────────────────────────
FONT = "Noto Sans CJK KR"
BG = "#12141A"
PANEL = "#1D212B"
INK = "#ECEFF4"
MUTED = "#8B93A5"
C1 = "#4FA9F0"   # 파랑
C2 = "#F2A541"   # 주황
C3 = "#62C48E"   # 초록
GLASS = "#BFD9EE"
WATER = "#3D9BE9"
WATER_TOP = "#9ED6FF"
WRONG = "#EF5B5B"

config.background_color = BG

S = 3.0          # 정육면체 한 변
H = S / 2


def T(s, size=40, color=INK, weight=NORMAL):
    return Text(s, font=FONT, font_size=size, color=color, weight=weight)


def caption_box(text, accent=C2, size=36, where=UP):
    """둥근 패널 + 왼쪽 강조 막대가 있는 자막."""
    t = T(text, size, INK, weight=MEDIUM)
    panel = RoundedRectangle(corner_radius=0.16, width=t.width + 0.9, height=t.height + 0.5,
                             fill_color=PANEL, fill_opacity=0.92, stroke_width=0)
    bar = RoundedRectangle(corner_radius=0.04, width=0.09, height=t.height + 0.2,
                           fill_color=accent, fill_opacity=1, stroke_width=0)
    bar.move_to(panel.get_left() + RIGHT * 0.25)
    t.move_to(panel).shift(RIGHT * 0.12)
    return VGroup(panel, bar, t).to_edge(where, buff=0.35)


def brand_tag():
    return T("외우지마 수학", 22, MUTED).to_corner(DR, buff=0.3)


# ── 3D 도형 헬퍼 ─────────────────────────────────────────────
def solid_face(pts, inside, color, opacity=0.96):
    """inside 점의 반대쪽을 바라보도록 꼭짓점 순서를 맞춘 면 (조명 음영이 일관되게)."""
    pts = [np.array(p, float) for p in pts]
    n = np.cross(pts[1] - pts[0], pts[2] - pts[1])
    if np.dot(n, np.mean(pts, axis=0) - inside) < 0:
        pts = pts[::-1]
    f = Polygon(*pts, fill_color=color, fill_opacity=opacity,
                stroke_color=INK, stroke_width=1.2, stroke_opacity=0.55)
    f.set_shade_in_3d(True)
    return f


def pyramid(base_pts, apex, color, opacity=0.96):
    base_pts = [np.array(p, float) for p in base_pts]
    apex = np.array(apex, float)
    inside = (np.mean(base_pts, axis=0) * 3 + apex) / 4
    faces = [solid_face(base_pts, inside, color, opacity)]
    for i in range(4):
        faces.append(solid_face([base_pts[i], base_pts[(i + 1) % 4], apex], inside, color, opacity))
    return VGroup(*faces)


def glass_cube(side):
    c = Cube(side_length=side, fill_color=GLASS, fill_opacity=0.10,
             stroke_color=INK, stroke_width=1.6, stroke_opacity=0.8)
    return c


def three_pyramids():
    """정육면체(중심 원점, 한 변 S)를 꼭짓점 P=(H,H,H)를 공유하는 사각뿔 3개로 나눈다.

    각 뿔의 밑면은 P의 반대편 면(x=-H, y=-H, z=-H)이고, 높이는 S.
    """
    P = np.array([H, H, H])
    v = lambda x, y, z: (x, y, z)
    base_x = [v(-H, -H, -H), v(-H, H, -H), v(-H, H, H), v(-H, -H, H)]
    base_y = [v(-H, -H, -H), v(H, -H, -H), v(H, -H, H), v(-H, -H, H)]
    base_z = [v(-H, -H, -H), v(H, -H, -H), v(H, H, -H), v(-H, H, -H)]
    pyrs = [pyramid(base_x, P, C1), pyramid(base_y, P, C2), pyramid(base_z, P, C3)]
    dirs = [LEFT, DOWN, IN]   # 각 뿔을 밑면 바깥쪽으로 밀어낼 방향
    return P, pyrs, dirs


def glass_cylinder(r, h, pos, ticks=True):
    """반투명 유리 원기둥: 벽 + 위/아래 테두리 + 1/3 눈금."""
    wall = Cylinder(radius=r, height=h, resolution=(48, 2), show_ends=False,
                    fill_color=GLASS, fill_opacity=0.10, stroke_width=0,
                    checkerboard_colors=False).move_to(pos + OUT * h / 2)
    bottom = Circle(radius=r, fill_color=GLASS, fill_opacity=0.12,
                    stroke_color=INK, stroke_width=2, stroke_opacity=0.7).move_to(pos)
    top = Circle(radius=r, stroke_color=INK, stroke_width=2.5, stroke_opacity=0.85).move_to(pos + OUT * h)
    g = VGroup(bottom, wall, top)
    if ticks:
        for k, lab in [(1, "1/3"), (2, "2/3")]:
            z = h * k / 3
            ring = DashedVMobject(Circle(radius=r * 1.005, stroke_color=INK, stroke_width=1.6,
                                         stroke_opacity=0.5), num_dashes=40).move_to(pos + OUT * z)
            t = T(lab, 26, MUTED).rotate(PI / 2, RIGHT).move_to(pos + RIGHT * (r + 0.45) + OUT * z)
            g.add(ring, t)
    return g


def water_column(r, lvl, pos):
    lvl = max(lvl, 0.001)
    body = Cylinder(radius=r, height=lvl, resolution=(48, 2), show_ends=False,
                    fill_color=WATER, fill_opacity=0.62, stroke_width=0,
                    checkerboard_colors=False).move_to(pos + OUT * lvl / 2)
    top = Circle(radius=r, fill_color=WATER_TOP, fill_opacity=0.85,
                 stroke_color=WATER_TOP, stroke_width=1.5).move_to(pos + OUT * lvl)
    return VGroup(body, top)


def glass_cone(r, h, water=True):
    """꼭짓점이 아래, 입구가 위인 유리 고깔(물 담긴). 원점 = 꼭짓점."""
    glass = Cone(base_radius=r, height=h, direction=IN, resolution=(8, 48),
                 fill_color=GLASS, fill_opacity=0.12, stroke_width=0, checkerboard_colors=False)
    rim = Circle(radius=r, stroke_color=INK, stroke_width=2.5, stroke_opacity=0.85).move_to(OUT * h)
    g = VGroup(glass, rim)
    wc = None
    if water:
        wc = Cone(base_radius=r * 0.93, height=h * 0.93, direction=IN, resolution=(8, 48),
                  fill_color=WATER, fill_opacity=0.6, stroke_width=0, checkerboard_colors=False)
        wtop = Circle(radius=r * 0.93, fill_color=WATER_TOP, fill_opacity=0.85,
                      stroke_width=0).move_to(OUT * h * 0.93)
        wc = VGroup(wc, wtop)
        g.add(wc)
    return g, wc


def floor_grid():
    plane = NumberPlane(x_range=[-8, 8, 1], y_range=[-5, 5, 1],
                        background_line_style={"stroke_color": INK, "stroke_width": 1,
                                               "stroke_opacity": 0.08},
                        axis_config={"stroke_opacity": 0})
    return plane


def shadow(r, pos, opacity=0.4):
    return Circle(radius=r, fill_color=BLACK, fill_opacity=opacity, stroke_width=0).move_to(pos + OUT * 0.005)


class Base3D(ThreeDScene):
    cap_where = UP

    def cap(self, text, accent=C2, size=36, old=None):
        """화면 위쪽(또는 cap_where) 고정 자막 패널."""
        t = caption_box(text, accent, size, self.cap_where)
        self.add_fixed_in_frame_mobjects(t)
        self.remove(t)
        if old is None:
            self.play(FadeIn(t, shift=DOWN * 0.15), run_time=0.6)
        else:
            self.play(FadeOut(old, shift=UP * 0.15), FadeIn(t, shift=DOWN * 0.15), run_time=0.6)
        return t

    def tag(self):
        b = brand_tag()
        self.add_fixed_in_frame_mobjects(b)
        return b

    def flat(self):
        self.stop_ambient_camera_rotation()
        self.set_camera_orientation(phi=0, theta=-90 * DEGREES, zoom=1, frame_center=ORIGIN)


# ── S1 질문 ──────────────────────────────────────────────────
class S1Hook(Base3D):
    def construct(self):
        self.flat()
        self.tag()
        f = T("뿔의 부피 = 1/3 × 밑넓이 × 높이", 56, weight=BOLD)
        self.play(Write(f), run_time=1.5)
        self.wait(0.6)
        third = f[5:8]   # "1/3" (공백 제외 인덱스)
        self.play(third.animate.set_color(C2).scale(1.25), run_time=0.6)
        q = T("그런데… 왜 하필 1/3일까?", 42, C2, weight=MEDIUM).next_to(f, DOWN, 0.8)
        self.play(FadeIn(q, shift=UP * 0.2))
        self.wait(0.8)
        sub = T("외우지 말고, 직접 잘라봅시다.", 34, MUTED).next_to(q, DOWN, 0.5)
        self.play(FadeIn(sub))
        self.wait(1.2)
        self.play(FadeOut(VGroup(f, q, sub)))


# ── S2 정육면체 → 사각뿔 3개 ────────────────────────────────
class S2CubeSplit(Base3D):
    def construct(self):
        self.set_camera_orientation(phi=62 * DEGREES, theta=-48 * DEGREES, zoom=0.78,
                                    frame_center=ORIGIN)
        self.tag()

        cube = glass_cube(S)
        c = self.cap("정육면체 하나가 있습니다")
        self.play(Create(cube), run_time=1.5)
        self.begin_ambient_camera_rotation(rate=0.16)
        self.wait(2)

        P, pyrs, dirs = three_pyramids()
        dot = Dot3D(P, radius=0.13, color=WRONG)
        c = self.cap("꼭짓점 하나를 골라서", WRONG, old=c)
        self.play(FadeIn(dot, scale=2.5))
        self.play(Flash(dot, color=WRONG, line_length=0.3, flash_radius=0.35))
        self.wait(0.6)

        c = self.cap("그 꼭짓점과 반대편 면들을 이으면…", old=c)
        for p in pyrs:
            self.play(FadeIn(p, scale=0.92), run_time=0.9)
        self.play(FadeOut(cube), run_time=0.6)
        self.wait(0.8)

        c = self.cap("사각뿔 3개로 나뉩니다", old=c)
        self.play(*[p.animate.shift(d * 2.3) for p, d in zip(pyrs, dirs)],
                  FadeOut(dot), run_time=2.2, rate_func=smooth)
        self.wait(3)

        c = self.cap("세 뿔은 모양도 크기도 똑같아요", C3, old=c)
        for p in pyrs:
            self.play(p.animate.scale(1.08), run_time=0.35)
            self.play(p.animate.scale(1 / 1.08), run_time=0.35)
        self.wait(0.8)

        # 설명할 땐 카메라를 멈추고, 밑면(y=-H 면)이 카메라 쪽을 보는 주황 뿔로 설명
        self.stop_ambient_camera_rotation()
        self.move_camera(phi=58 * DEGREES, theta=-38 * DEGREES, run_time=1.5)
        c = self.cap("밑면 = 정육면체의 한 면,  높이 = 정육면체의 한 변", old=c, size=32)
        others = VGroup(pyrs[0], pyrs[2])
        self.play(others.animate.set_fill(opacity=0.18).set_stroke(opacity=0.2), run_time=0.6)
        base = pyrs[1][0]   # 주황 뿔의 밑면
        self.play(base.animate.set_fill(WRONG, 1), run_time=0.8)
        apex = P + dirs[1] * 2.3
        foot = np.array([H, -H, H]) + dirs[1] * 2.3
        h_line = DashedLine(apex, foot, color=INK, stroke_width=6)
        self.play(Create(h_line), run_time=1)
        self.wait(2.5)
        self.play(FadeOut(h_line), base.animate.set_fill(C2, 0.96),
                  others.animate.set_fill(opacity=0.96).set_stroke(opacity=0.55), run_time=0.8)
        self.begin_ambient_camera_rotation(rate=0.16)

        c = self.cap("다시 합치면 → 원래 정육면체", old=c)
        self.play(*[p.animate.shift(-d * 2.3) for p, d in zip(pyrs, dirs)],
                  run_time=2.2, rate_func=smooth)
        self.wait(2)
        self.stop_ambient_camera_rotation()
        self.play(FadeOut(VGroup(*pyrs)), FadeOut(c))


# ── S3 공식 연결 ─────────────────────────────────────────────
class S3Formula(Base3D):
    def construct(self):
        self.flat()
        self.tag()
        l1 = T("뿔 3개  =  정육면체 1개", 50, weight=BOLD)
        l2 = T("뿔 1개  =  정육면체의 1/3", 50, weight=BOLD)
        l3 = T("= 1/3 × 밑넓이 × 높이", 56, C3, weight=BOLD)
        g = VGroup(l1, l2, l3).arrange(DOWN, buff=0.6)
        for l in g:
            self.play(Write(l), run_time=1.2)
            self.wait(0.6)
        box = SurroundingRectangle(l3, color=C3, buff=0.22, corner_radius=0.12)
        self.play(Create(box))
        note = T("정육면체 부피 = 밑넓이 × 높이 이니까", 30, MUTED).next_to(box, DOWN, 0.4)
        self.play(FadeIn(note))
        self.wait(2)
        self.play(FadeOut(VGroup(g, box, note)))


# ── S4 원뿔 → 원기둥 물 붓기 ────────────────────────────────
class S4ConePour(Base3D):
    def construct(self):
        r, h = 1.1, 2.4
        cyl_pos = RIGHT * 1.3
        cone_home = LEFT * 2.0 + OUT * 0.5     # 고깔 꼭짓점 위치
        self.set_camera_orientation(phi=72 * DEGREES, theta=-80 * DEGREES, zoom=1.05,
                                    frame_center=OUT * 1.55)
        self.cap_where = DOWN      # 기울인 고깔이 위쪽을 쓰므로 자막은 아래로
        self.tag()
        c = self.cap("모든 뿔이 그럴까?  원뿔로 확인해봐요")

        floor = floor_grid()
        cyl = glass_cylinder(r, h, cyl_pos)
        cone, cone_water = glass_cone(r, h)
        cone.shift(cone_home)
        sh_cyl = shadow(r * 1.1, cyl_pos)
        sh_cone = shadow(r * 0.6, cone_home + IN * 0.5, 0.3)

        self.play(FadeIn(floor), run_time=0.6)
        self.play(FadeIn(sh_cyl), FadeIn(cyl), FadeIn(sh_cone), FadeIn(cone), run_time=1.4)
        c = self.cap("밑면과 높이가 같은 원뿔과 원기둥", old=c)
        self.wait(1.5)

        lvl = ValueTracker(0.0)
        water = always_redraw(lambda: water_column(r * 0.96, lvl.get_value(), cyl_pos))
        self.add(water)

        theta = 105 * DEGREES
        mouth_dir = np.array([np.sin(theta), 0, np.cos(theta)])        # 기울인 뒤 입구 방향
        lip_off = r * np.array([np.cos(theta), 0, -np.sin(theta)])     # 입구 중심 → 가장 낮은 테두리
        lip = cyl_pos + LEFT * 0.35 + OUT * (h + 0.3)                  # 물이 떨어지는 테두리 위치
        pour_pt = lip - lip_off                                        # 그때의 입구 중심

        for i in range(1, 4):
            c = self.cap(f"원뿔 가득, {i}번째 붓기", C1, old=c)
            if i > 1:   # 다시 물 채우기
                self.play(cone_water[0].animate.set_fill(opacity=0.6),
                          cone_water[1].animate.set_fill(opacity=0.85), run_time=0.6)
            home_center = cone.get_center()
            mouth_after = home_center + mouth_dir * h / 2
            self.play(cone.animate.rotate(theta, axis=UP).shift(pour_pt - mouth_after),
                      FadeOut(sh_cone), run_time=1.2, rate_func=smooth)

            stream = always_redraw(lambda: Line(
                lip,
                lip * np.array([1, 1, 0]) + OUT * max(lvl.get_value(), 0.02),
                stroke_color=WATER, stroke_width=12, stroke_opacity=0.9))
            self.play(Create(stream), run_time=0.3)
            self.play(lvl.animate.set_value(h * i / 3),
                      cone_water.animate.set_fill(opacity=0),
                      run_time=2.0, rate_func=linear)
            self.play(Uncreate(stream), run_time=0.25)
            self.remove(stream)

            self.play(cone.animate.shift(-(pour_pt - mouth_after)).rotate(-theta, axis=UP),
                      FadeIn(sh_cone), run_time=1.1, rate_func=smooth)
            self.wait(0.3)

        c = self.cap("딱 3번에 가득!  원뿔 = 원기둥의 1/3", C3, old=c)
        rim_flash = Circle(radius=r * 1.02, stroke_color=C3, stroke_width=6).move_to(cyl_pos + OUT * h)
        self.play(Create(rim_flash), run_time=0.6)
        self.play(FadeOut(rim_flash), run_time=0.4)
        self.move_camera(phi=66 * DEGREES, theta=-62 * DEGREES, run_time=2.5)
        self.wait(1.5)
        water.clear_updaters()
        self.play(FadeOut(VGroup(cyl, cone, water, floor, sh_cyl, sh_cone)), FadeOut(c))
        self.cap_where = UP


# ── S5 예제 ──────────────────────────────────────────────────
class S5Examples(Base3D):
    def construct(self):
        self.set_camera_orientation(phi=66 * DEGREES, theta=-84 * DEGREES, zoom=0.85,
                                    frame_center=OUT * 0.9)
        self.tag()
        home = LEFT * 3.4
        floor = floor_grid()
        self.add(floor)

        # 예제 ① 사각뿔: 밑면 6×6, 높이 5
        c = self.cap("예제 ①  밑면 6×6, 높이 5인 사각뿔", C1)
        a, hh = 2.4, 2.0   # 화면용 크기 (6:5 비율)
        base = [(-a/2, -a/2, 0), (a/2, -a/2, 0), (a/2, a/2, 0), (-a/2, a/2, 0)]
        pyr = pyramid(base, (0, 0, hh), C1).shift(home)
        box = Prism(dimensions=[a, a, hh], fill_color=GLASS, fill_opacity=0.08,
                    stroke_color=INK, stroke_width=1.4, stroke_opacity=0.6).move_to(home + OUT * hh / 2)
        sh = Square(a * 1.1, fill_color=BLACK, fill_opacity=0.35, stroke_width=0).move_to(home + OUT * 0.005)
        self.play(FadeIn(sh), FadeIn(pyr), run_time=1)
        self.play(Create(box), run_time=1)
        sol = VGroup(
            T("같은 밑면·높이의 기둥 = 6 × 6 × 5 = 180", 32),
            T("뿔은 그 1/3", 32, MUTED),
            T("= 180 ÷ 3 = 60", 46, C3, weight=BOLD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT, buff=0.6).shift(DOWN * 0.2)
        self.add_fixed_in_frame_mobjects(sol)
        self.remove(sol)
        for s in sol:
            self.play(FadeIn(s, shift=RIGHT * 0.15), run_time=0.7)
            self.wait(0.5)
        self.wait(1.5)
        self.play(FadeOut(VGroup(pyr, box, sh, sol)))

        # 예제 ② 원뿔: 반지름 3, 높이 4 (혼자 풀기)
        c = self.cap("예제 ②  반지름 3, 높이 4인 원뿔  ·  혼자 풀어봐요", C2, old=c, size=32)
        r, h = 1.35, 1.8
        cone = Cone(base_radius=r, height=h, direction=OUT, resolution=(8, 48),
                    fill_color=C2, fill_opacity=0.97, stroke_width=0,
                    checkerboard_colors=False, show_base=True)
        cone.shift(home + OUT * h)   # direction=OUT: 원점=꼭짓점, 밑면은 아래
        cyl = glass_cylinder(r, h, home, ticks=False)
        sh2 = shadow(r * 1.1, home)
        self.play(FadeIn(sh2), FadeIn(cone), FadeIn(cyl), run_time=1.2)

        tip = T("⏸  영상을 멈추고 풀어보세요", 38, C2, weight=MEDIUM).to_edge(DOWN, buff=0.8)
        self.add_fixed_in_frame_mobjects(tip)
        self.remove(tip)
        self.play(FadeIn(tip))
        self.begin_ambient_camera_rotation(rate=0.18)
        self.wait(3)
        self.stop_ambient_camera_rotation()
        self.play(FadeOut(tip))

        sol2 = VGroup(
            T("원기둥 = π × 3² × 4 = 36π", 32),
            T("원뿔은 그 1/3", 32, MUTED),
            T("= 12π", 50, C3, weight=BOLD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT, buff=1.0).shift(DOWN * 0.2)
        self.add_fixed_in_frame_mobjects(sol2)
        self.remove(sol2)
        for s in sol2:
            self.play(FadeIn(s, shift=RIGHT * 0.15), run_time=0.7)
            self.wait(0.5)
        self.wait(2)
        self.play(FadeOut(VGroup(cone, cyl, sh2, sol2, floor)), FadeOut(c))


# ── S6 정리 ──────────────────────────────────────────────────
class S6Outro(Base3D):
    def construct(self):
        self.flat()
        l1 = T("1/3이 헷갈리면?", 40, MUTED)
        l2 = T("외우지 말고, 정육면체를 3개로 잘라보세요.", 46, INK, weight=BOLD)
        g = VGroup(l1, l2).arrange(DOWN, buff=0.4)
        self.play(FadeIn(l1))
        self.play(Write(l2))
        self.wait(1.5)
        logo = T("외우지마 수학", 68, C2, weight=BOLD)
        self.play(FadeOut(g), FadeIn(logo, scale=1.1))
        self.wait(1.5)


# ── 전체 이어붙이기 ──────────────────────────────────────────
class Ep02Full(Base3D):
    def construct(self):
        for Sc in [S1Hook, S2CubeSplit, S3Formula, S4ConePour, S5Examples, S6Outro]:
            Sc.construct(self)
            self.clear()
            self.stop_ambient_camera_rotation()
