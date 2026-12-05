"""Miniature YouTube 1280×720 (ép. 1) : cd geometric_phase/video/scenes && manim -s -r 1280,720 thumb.py Thumbnail
Le globe coiffé du cône de papier tangent au parallèle de Paris (comme dans f03), et la question « WHY 271°? »."""
from sc import np, VGroup, Tex, FG, MUTED, VEC, BG, UP, DOWN, LEFT, RIGHT
from manim import ThreeDScene, Text, BOLD
import f03_cone as f3
from globe import globe


class Thumbnail(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=f3.PHI, theta=f3.THETA)
        self.add(globe(f3.V, res=(48, 96)).shift(f3.C), f3.Cone.cone_mob(None, 0.0))
        t1 = Text("WHY", font="DejaVu Sans", weight=BOLD, font_size=80, color=FG)
        t2 = Text("271°?", font="DejaVu Sans", weight=BOLD, font_size=120, color=VEC)
        t3 = Text("Foucault's pendulum, Paris", font="DejaVu Sans", font_size=34, color=MUTED)
        txt = VGroup(t1, t2, t3).arrange(DOWN, buff=0.25).move_to(np.array([3.55, 0.2, 0]))
        for m in (t1, t2):
            m.set_stroke(BG, 8, background=True)
        self.add_fixed_in_frame_mobjects(txt)
