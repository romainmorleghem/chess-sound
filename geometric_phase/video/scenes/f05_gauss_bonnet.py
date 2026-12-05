"""f05 · Gauss–Bonnet. Ce que tourne la boucle + la courbure à l'intérieur = 360° : cercle de Paris (271° + 89°),
triangle à trois angles droits (3 × 90° + 90°), boucle sur une table (360° + 0°). Formule générale ;
conclusion : holonomie = phase géométrique. Vérifications : validate.py §f05."""
from sc import Narrated, np, VGroup, Tex, MathTex, FG, MUTED, VEC, PURPLE, UP, DOWN, LEFT, RIGHT, ORIGIN
from manim import (FadeIn, FadeOut, Write, Create, Transform, Polygon, Circle, Ellipse, Rectangle, VMobject, Line,
                   GrowFromEdge, ManimColor, Annulus)

LAT = np.radians(48.85)
OCEAN = ManimColor("#1F3B5C")
X0, X1 = -2.3, 3.7                              # barre : 360° = X1 − X0


def globe_icon(center, r=0.72, e=np.radians(22)):
    c = Circle(radius=r, fill_color=OCEAN, fill_opacity=1, stroke_color=ManimColor("#6F8AA8"), stroke_width=1.5)
    return c.move_to(center)


def proj(center, r, lat, lon, e=np.radians(22)):
    """Projection orthographique d'un point du globe (vue d'élévation e, longitude 0 face à nous)."""
    x = r * np.cos(lat) * np.sin(lon)
    y = r * (np.sin(lat) * np.cos(e) - np.cos(lat) * np.cos(lon) * np.sin(e))
    return center + np.array([x, y, 0])


def cap_icon(center, r=0.72, e=np.radians(22)):
    """Globe vu d'en haut-devant : calotte au-dessus du parallèle de Paris (violet), parallèle visible (or)."""
    out = VGroup(globe_icon(center, r))
    L0 = np.arccos(-np.tan(LAT) * np.tan(e))          # longitude où le parallèle passe derrière le bord du disque
    arc = [proj(center, r, LAT, lo) for lo in np.linspace(-L0, L0, 60)]
    a1 = np.arctan2(*(arc[-1] - center)[[1, 0]])
    a2 = np.arctan2(*(arc[0] - center)[[1, 0]])
    if a2 < a1:
        a2 += 2 * np.pi
    limb = [center + r * np.array([np.cos(a), np.sin(a), 0]) for a in np.linspace(a1, a2, 40)]
    out.add(Polygon(*arc, *limb, fill_color=PURPLE, fill_opacity=0.55, stroke_width=0))
    out.add(VMobject(stroke_color=VEC, stroke_width=4).set_points_as_corners(arc))
    return out


def tri_icon(center, r=0.72):
    out = VGroup(globe_icon(center, r))
    a, b = -np.pi / 4, np.pi / 4
    side1 = [proj(center, r, la, a) for la in np.linspace(np.pi / 2, 0, 25)]
    side2 = [proj(center, r, 0, lo) for lo in np.linspace(a, b, 25)]
    side3 = [proj(center, r, la, b) for la in np.linspace(0, np.pi / 2, 25)]
    out.add(Polygon(*side1, *side2, *side3, fill_color=PURPLE, fill_opacity=0.55, stroke_color=VEC, stroke_width=4))
    return out


def blob_icon(center, r=0.7):
    t = np.linspace(0, 2 * np.pi, 120)
    rr = r * (1 + 0.18 * np.sin(3 * t) + 0.08 * np.cos(2 * t))
    pts = [center + np.array([rr[k] * np.cos(t[k]), 0.8 * rr[k] * np.sin(t[k]), 0]) for k in range(len(t))]
    return VGroup(Rectangle(width=1.9, height=1.5, fill_color=ManimColor("#2A2F38"), fill_opacity=1, stroke_width=0)
                  .move_to(center), Polygon(*pts, stroke_color=VEC, stroke_width=4, fill_opacity=0))


def bar(y, gold, purple, glab, plab):
    """Barre : partie or (ce que tourne la boucle) + partie violette (courbure intérieure) = 360°."""
    k = (X1 - X0) / 360
    out = VGroup()
    xg = X0 + gold * k
    g = Rectangle(width=max(gold * k, 1e-3), height=0.42, fill_color=VEC, fill_opacity=0.9, stroke_width=0)
    g.move_to(np.array([X0 + gold * k / 2, y, 0]))
    out.add(g)
    out.add(Tex(glab, font_size=26, color=VEC).move_to(np.array([X0 + max(gold * k, 2.4) / 2, y + 0.45, 0])))
    if purple > 0:
        p = Rectangle(width=purple * k, height=0.42, fill_color=PURPLE, fill_opacity=0.9, stroke_width=0)
        p.move_to(np.array([xg + purple * k / 2, y, 0]))
        out.add(p)
        out.add(Tex(plab, font_size=26, color=PURPLE).move_to(np.array([min(xg + purple * k / 2, X1 - 0.6), y - 0.47, 0])))
    else:
        out.add(Tex(plab, font_size=26, color=PURPLE).move_to(np.array([X1 - 0.9, y - 0.47, 0])))
    out.add(Line(np.array([X1, y - 0.32, 0]), np.array([X1, y + 0.32, 0]), stroke_color=FG, stroke_width=3))
    out.add(MathTex(r"=360^\circ", font_size=32, color=FG).move_to(np.array([X1 + 0.85, y, 0])))
    return out


class GaussBonnet(Narrated):
    def construct(self):
        self.chapter("6 · A theorem by Gauss and Bonnet")
        ys = (1.75, -0.15, -2.05)
        icons = VGroup(cap_icon(np.array([-4.9, ys[0], 0])), tri_icon(np.array([-4.9, ys[1], 0])),
                       blob_icon(np.array([-4.9, ys[2], 0])))
        bars = VGroup(bar(ys[0], 271, 89, r"the circle turns: $271^\circ$", r"cap: $89^\circ$"),
                      bar(ys[1], 270, 90, r"3 corners: $3 \times 90^\circ$", r"area: $90^\circ$"),
                      bar(ys[2], 360, 0, r"the loop turns once: $360^\circ$", r"flat: $0^\circ$"))
        self.say("Let us collect what we have found. Walk around the circle of Paris. On the globe, you are not going "
                 "straight: you keep turning, towards the pole.", FadeIn(icons[0]))
        self.say("How much in total? Unroll the cone: the circle becomes an arc of two hundred and seventy-one "
                 "degrees. And the curvature inside, the area of the cap, is eighty-nine degrees. Together: three "
                 "hundred and sixty.", FadeIn(bars[0], lag_ratio=0.2))
        self.say("The triangle: its sides are great circles, so you only turn at the three corners, ninety degrees "
                 "each. Plus its area, ninety degrees. Three hundred and sixty again.", FadeIn(icons[1]),
                 FadeIn(bars[1], lag_ratio=0.2))
        self.say("And any loop on a flat table: you turn exactly once, three hundred and sixty degrees, and there is "
                 "no curvature inside.", FadeIn(icons[2]), FadeIn(bars[2], lag_ratio=0.2))
        self.clear(VGroup(icons, bars), hold=1.5)

        # ---- le théorème
        t1 = Tex(r"for any loop around a patch of any surface:", font_size=36, color=FG).move_to(2.6 * UP)
        f = MathTex(r"\oint k_g\, ds", r"\;+\;", r"\sum_i \theta_i", r"\;+\;", r"\iint K\, dA", r"\;=\;2\pi",
                    font_size=54).move_to(1.2 * UP)
        f[0].set_color(VEC)
        f[2].set_color(VEC)
        f[4].set_color(PURPLE)
        labs = VGroup(Tex(r"turning\\ along the way", font_size=26, color=VEC).next_to(f[0], DOWN, buff=0.35),
                      Tex(r"turning\\ at the corners", font_size=26, color=VEC).next_to(f[2], DOWN, buff=0.35),
                      Tex(r"curvature\\ inside", font_size=26, color=PURPLE).next_to(f[4], DOWN, buff=0.35),
                      Tex(r"one full turn", font_size=26, color=FG).next_to(f[5], DOWN, buff=0.35))
        self.say("This is a theorem, found by Gauss, and completed by Bonnet in 1848. For any loop around a patch of "
                 "any surface: how much the loop turns, plus the curvature inside, makes exactly one full turn.",
                 FadeIn(t1), Write(f), FadeIn(labs), run_time=2.5)
        t2 = Tex(r"curvature can be measured from the inside, by walking", font_size=32, color=MUTED).move_to(1.1 * DOWN)
        self.say("It means that curvature can be measured from the inside, just by walking around and carrying an "
                 "arrow. No need to leave the surface. That is exactly what Foucault's pendulum does.", FadeIn(t2))
        self.clear(VGroup(t1, f, labs, t2))

        # ---- ouverture
        o1 = Tex(r"the turn a loop leaves on an arrow: a \emph{holonomy}", font_size=38, color=FG).move_to(2.0 * UP)
        o2 = Tex(r"in physics: a \emph{geometric phase}", font_size=38, color=VEC).move_to(1.2 * UP)
        o3 = Tex(r"it does not depend on how fast you go,\\ only on the shape of the loop", font_size=32,
                 color=MUTED).move_to(0.1 * UP)
        self.say("The turn that a loop leaves on an arrow has a name: a holonomy. In physics, it is called a geometric "
                 "phase. It does not depend on how fast you go around, only on the shape of the loop.",
                 FadeIn(o1), FadeIn(o2), FadeIn(o3))
        self.say("We will meet it again.")
        self.clear(VGroup(o1, o2, o3), hold=2.0)
