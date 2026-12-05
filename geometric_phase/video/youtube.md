# YouTube — Foucault's pendulum (geometric phases, ep. 1)

## Title (proposals, recommended first)
1. Foucault's Pendulum Is Pure Geometry
2. Why Does Foucault's Pendulum Turn? A Paper Cone Explains It
3. Carry an Arrow Around the Earth: Foucault's Pendulum, Explained
4. The Geometry Behind Foucault's Pendulum
5. Foucault's Pendulum and the Curvature of the Earth

(The thumbnail: the video's diagram, the globe seen from above the North Pole, tangent floors all around the parallel of Paris with north (white) and the plane of swing (red, like the words "FOUCAULT'S PENDULUM"), carried without turning; back at the start, the plane has turned. Text: "FOUCAULT'S PENDULUM IS PURE GEOMETRY", so titles 2 or 3 avoid repeating it.)

## Thumbnail
`geometric_phase/video/thumbnail.png` (1280×720). Source: `geometric_phase/video/scenes/thumb.py`
(`cd geometric_phase/video/scenes && manim -s -r 1280,720 thumb.py Thumbnail`)

## Description
In 1851, in the Panthéon in Paris, Léon Foucault hung a 28 kg ball from a 67 m wire and let it swing. Nothing pushes it sideways, and yet the line along which it swings slowly turns: about 11° per hour, 271° per turn of the Earth. At the North Pole it would make a full turn in a day; at the equator it would not turn at all. Why 360° × sin(latitude)?

The usual answer speaks of forces in a rotating frame. This video takes another road: pure geometry.

• carrying an arrow "without turning it": on a table it comes back unchanged; on a globe it comes back rotated, by the area of the loop
• a strip of paper: it lies flat on the equator, but follows a great circle elsewhere, and wrinkles if you force it along a parallel
• a paper cone, tangent to the globe along the parallel of Paris: unroll it, and the 271° appear on flat paper, with a missing wedge of 89°
• why the pendulum is such an arrow, from the North Pole to the equator
• the theorem of Gauss and Bonnet: how much a loop turns, plus the curvature inside, makes one full turn
• the rotation a loop leaves on an arrow: a holonomy, or in physics, a geometric phase

A note of honesty: the geometric picture holds because the pendulum swings thousands of times during one day; the full calculation with the Coriolis force gives the same result. Every number on screen is checked numerically.

Chapters
0:00 Foucault's pendulum
0:54 Carrying an arrow
2:34 A strip of paper
3:48 The cone
5:29 The pendulum, explained
7:14 A theorem by Gauss and Bonnet

References
• L. Foucault, Démonstration physique du mouvement de rotation de la Terre au moyen du pendule, Comptes rendus de l'Académie des sciences 32, 135 (1851)
• J. Sommeria, Comptes Rendus Physique (2017), doi:10.1016/j.crhy.2017.11.003 (Foucault's experiment)
• arXiv:1701.01666, From Foucault's Pendulum to the Gauss–Bonnet Theorem
• arXiv:0805.1136, Rotation of the swing plane of Foucault's pendulum and Thomas spin precession: two faces of one coin

#physics #math #geometry #foucaultpendulum #curvature
