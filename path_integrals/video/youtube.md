# YouTube — No Plate at All

## Title (chosen)
A Little Story About the Feynman Path Integral

(Spelling: Feynman, one n. The thumbnail says "Infinitely many slits = no wall?", which complements the title.)
Earlier options: Keep Drilling Holes Until the Wall Disappears · The Student Who Drilled Too Many Holes ·
Spy on an Electron and It Takes a Path

## Thumbnail
`path_integrals/video/thumbnail.png` (1280×720) — source: `path_integrals/video/scenes/thumb.py`
(`cd path_integrals/video/scenes && manim -s -r 1280,720 thumb.py Thumbnail`)

## Description
A student in a quantum mechanics class asks an annoying question. Two slits: the electron goes through both, and the amplitudes interfere. Fine. What about three slits? Four? A second wall full of holes behind the first? A third? And what if we drill so many holes that there is no wall left at all?

This fable (told by the physicist Tony Zee; we gave the student a famous name) leads straight to Feynman's path integral. In this video we do exactly what the student asked, on a computer, without cheating:

• two slits, honestly: one arrow per route, and how the arrow turns along the way
• real slits have a width: every point of every slit is a route
• more walls: 12 routes, then 60, all adding their arrows
• keep drilling: 900,000 routes, and the pattern turns into a free particle, exactly
• with walls everywhere, a route becomes any path at all, and the turning of the arrow becomes the action: amplitude = Σ e^{iS/ħ}
• then the student puts a spy behind a slit: the fringes fade, and we find the rule for when arrows add and when only probabilities do
• spies at some slits, at some walls, at every hole
• spies everywhere along the way: no fringes left, each single particle draws a path, and every look gives it a kick (checked against an exact formula)
• why a baseball has a path: decoherence

Everything on screen is computed with our own simulations, and checked against exact formulas: the sum over routes agrees with the exact result to 14 digits.

Chapters
0:00 A fable: what if there is no wall at all?
1:26 Two slits, honestly
3:22 More walls
4:46 No wall at all: Feynman's rule appears
6:54 Spies
8:58 Spies everywhere: how a path appears
10:39 What the student found

References
• A. Zee, Quantum Field Theory in a Nutshell, chapter I.2 (the fable of the student and the holes)
• R. P. Feynman, A. R. Hibbs, Quantum Mechanics and Path Integrals
• R. P. Feynman, QED: The Strange Theory of Light and Matter (the arrows)
• W. H. Zurek, Decoherence, einselection, and the quantum origins of the classical, Rev. Mod. Phys. 75, 715 (2003)

#physics #quantummechanics #feynman #pathintegral #doubleslit
