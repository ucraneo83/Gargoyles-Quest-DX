GARGOYLE'S QUEST DX - Game Boy Color version
============================================
The 1990 Game Boy game in colour, with the palettes of its NES sequel, Gargoyle's Quest II.

FILES
  Gargoyle's Quest DX.gbc  the game (always this name, so save states keep working)
                           Until build 19 it was called gargoyles-quest-dx.gbc. An emulator finds a save by the
                           name of the game: to go on with yours, give the save the new name too, for example
                           gargoyles-quest-dx.srm -> Gargoyle's Quest DX.srm (the same for .sav and save states)
  gargoyles-quest-dx.ips   the same as a patch for "Gargoyle's Quest (USA, Europe).gb"
                           (131,072 bytes, CRC32 0030E61F, MD5 63e3f5f4b90f17bdf6d2f2aed515e248)

WHAT CHANGED
  - Colour everywhere: title, story, password screen, towns, world map, stages, bosses, status bar.
  - The colour numbers are the NES sequel's: red Firebrand with blue wings, olive land with grey
    peaks, crimson sea, purple roofs, orange rock, night skies, white text on black boxes
    (the story is on white paper).
  - On an original (grey) Game Boy it still runs, in the original shades.
  - Levels, music, controls, difficulty and passwords are untouched.
  - AUTOSAVE (not in the original): the game saves by itself whenever you leave a stage, a town, a room or
    a battle of the map. CONTINUE then stands on the title screen, below START and PASSWORD, and brings
    you back to that place with everything you had. It does not save on entering a stage or after losing
    all lives. There is one save: a new game replaces it the first time it saves.
    It is an ordinary battery save (.sav / .srm). RetroArch writes it to the memory card when the game is
    closed: use "Close Content", or set Settings > Saving > SaveRAM Autosave Interval.
  - A few tiles are redrawn for colour only (Firebrand's wing edge, map castles, trees, slopes, spikes and others); the grey
    version keeps the original drawings.
  - The light line the original draws round its characters (white on white there) is left out in colour, where
    it was a coloured fringe. Shots and explosions keep it, one shade darker.
  - The fire in the burning windows moves (only in colour; the original's stands still).
  - The game runs the GBC at double speed for the colour work, so heavy scenes may slow down less.

WHAT TO LOOK AT WHEN TESTING
  - a block or enemy in a colour that does not fit (say the place, a screenshot is best)
  - parts of one enemy in two colours that do not belong together
  - the last boss: the parts of him that move (head, arms) against his body
  - flicker or wrong colours for a moment when a new area scrolls in

NOT TESTED
  - a real Game Boy Color
  - a complete play from start to end by a person

ABOUT THE CODE
  The code this project adds was built with Claude, from Anthropic, under the maintainer's
  supervision. It is under the MIT License; please quote the source.
  The original game is Capcom's work, not ours.

BUILDS
  1   F1832FE9   2026-12-23   first colour version
  2   8F13EB0D   2026-12-23   Firebrand: arms, hands and face red in every pose, blue only on the wings;
                              fireballs of all levels red; fire in the burning windows (stages 1 and 6);
                              castles and statues of the map solid, their door no longer blue;
                              doors of the third stage darker; explosions red
  3   2BB89A2B   2026-12-23   bosses: each one has one colour in every pose. The last boss and the seated
                              king had arms of another colour than the body, the elephant boss an arm
                              that turned yellow, the winged boss green feet, the flying boss three
                              colours, the digging boss a blue cap; also the octopus and the pod
  4   C7E4A3A9   2026-12-24   story and ending pages: margin, torn edge and folded corner in one paper colour;
                              title: no more red in the letters; burning city: the building is grey like
                              its windows, no pale triangles on the slopes, no orange crumbs on the
                              window frames (sixth stage too)
  5   EF110EDD   2026-12-24   spikes that hang or stand before an open sky show the sky behind them, not black:
                              cliff caves, third stage; before the lit water in the sixth stage.
                              The same spikes deeper in the caves keep their dark background
  6   7D822D95   2026-12-24   third stage: no stray pink dots around the spikes; the spikes at the foot of the
                              mountains have the blue behind them too
  7   B9B56176   2026-12-24   story and ending: white paper with brown letters; Firebrand: no blue dots on the
                              shoulder; the holes of the flames no longer blink yellow under his feet; the
                              dead trees of the burning city: branches in the colours of the trunk; no stray
                              dots around the trees of the stages and towns and the mountains, trees,
                              skulls and statues of the map
  8   37279ECD   2026-12-24   the fire in the windows moves (burning city and sixth stage). This is new:
                              the original's does not
  9   A43C3995   2026-12-24   Firebrand: quieter wings (slate blue instead of pale blue); no red lines or
                              dots on the wings when he flies, walks or shoots; all red, no blue dots,
                              when he holds on to a wall; burning city: nothing blinks at his feet on top
                              of the dead tree
 10   7686089C   2026-12-24   characters that overlap no longer flicker through each other, in every stage;
                              where a screen line has more than ten sprites they still take turns, as in the
                              original. Firebrand on a wall: the loose dots beside him are gone, a hand and
                              a foot hold the wall
 11   F23BF6BC   2026-12-25   menus: the arrow (TALK USE LVL CHK), the numbers of the level screen, the arrows of the
                              dialogue boxes (go on, YES / NO), arrow and block of the password screen and the square round the chosen shot were black on black;
                              the ending: every scene in the colours of its place (all had those of the last
                              boss's room), the story and the last page on white paper, the burning city grey
                              with fire in its windows; title: no grey boxes behind the letters when it
                              flashes; READY and GAME OVER are white on black (READY blinked as a white bar);
                              spikes before an open sky keep the sky behind them while a scene fades
 12   B136DB15   2026-12-25   status bar: lost life is a white ring, not a red one with a blue middle; the
                              pictures of the shots are red as the shots, Firebrand's has no blue
                              in it; his wings are filled with a dark blue and their lines
                              are black (it was the other way round)
 13   75E96C88   2026-12-25   burning city: Firebrand's wings a little lighter, before its grey bricks
                              ending: FIREBRAND can be read (it was "_IR_BRAN_" in a white box) and the city
                              keeps its colours after the lightning
 14   FEDCB123   2026-12-25   autosave and CONTINUE; title menu: START and PASSWORD in one row;
                              Firebrand: no loose red dots behind his head, behind his legs and between them,
                              standing, walking, shooting, jumping and flying: his legs are solid; on a wall
                              his folded wing is there again; burning city, second half: the pale yellow
                              blocks under the ceiling are the grey of the wall
 15   35BB35FC   2026-12-25   no fringe round enemies, bosses, townspeople and the Firebrand of the map;
                              Firebrand has his anklets again: his legs are the original's in every pose, no
                              loose bits at his arms and hip; when he spits fire at a wall his other wing is
                              seen below him; townspeople keep one colour whichever way they turn (white
                              ghosts became yellow when they talked); the insect of the second stage is pink
                              in every pose; boss of the third stage: his wings no longer change between
                              blue and purple; boss of the fourth stage: no green part; pickups without a
                              bright line; life dots and pictures of the pause panel without orange; title:
                              no frame in the logo when it flashes; last boss: his right thigh is no longer
                              green; after GAME OVER the arrow of the talk boxes can be seen again; map: no
                              grey shadow beside the building, the statue and the caves
 16   BB3791BE   2026-12-25   stone bridge of the third road and of the burning city: black outline and the sky
                              round it (it had a white outline on black); Firebrand on a wall: raised arm in
                              both reds, no dots of his hand and foot over the rock; standing, walking and
                              shooting: no black dot below the tip of his wing; long step: no blue line at his
                              hip, both reds on the foot behind
 17   E6E8106D   2026-12-26   Firebrand's arms in both reds in every animation, as in the original: the arm
                              beside his folded wing was one dark red (the wing keeps its blue, it is a sprite
                              of its own behind the arm now); on a wall his raised arm goes from his head to his
                              hand, it was two loose blocks before a black sky
 18   AA3C42E1   2026-12-26   START and PASSWORD ask first when there is an autosave, which the game they begin
                              would write over (NO, YES); slopes to walk on in the second and fifth stage have the colour of
                              the ground, no longer that of the spikes; Firebrand on a wall: his raised arm is
                              the original's, dot for dot, with its bracelet; spitting fire there, the wing below
                              him has its fingers and a dark border; his hand and foot are seen whole on
                              the wall; on the map, seen from the side: no loose dots at his leg
                              behind
 19   E7B9E4CA   2026-12-26   the ground that costs two points of life at once is lava: on the roads (it was
                              purple) and in the two stages where it looked like blue ice; the stones of the
                              bridge over it are grey on every road (pink on the first ones since build 16),
                              without a black outline
 20   BF397B30   2026-12-27   enemies, bosses and townspeople have back the light dots inside their black outline
                              that went away with the light line round them in build 15: ribs and tips of
                              wings, fingertips, soles, the stripe on the fly's body
                              The game's file is called Gargoyle's Quest DX.gbc from here on: rename your save as well
 21   D7DD39CD   2026-12-27   the small Firebrand beside the lives in the pause panel is clear: his body has the
                              colour and his lines are black; it was the other way round and looked broken
 22   FF503892   2026-12-27   from a play through the whole game: FIREBRAND is spelled right in the ending (its E
                              and D were bits of stone since build 16); the cave with the sinking sand (stage 4)
                              has no blue strip over the sand any more; the secret passage of Bymon is brown
                              rock, it was pink
 23   FFC963E4   2026-12-28   the worn spots in the far walls of stages 2 and 4 have the colour of the wall;
                              they were orange blocks that looked like solid rock.
                              The bricks over the way down in stage 4 too, they were yellow-green.
                              Holes in roofs and floors, gravestones, stones and craters have the colour of the
                              ground they are in; the field round the last castle is no longer chequered.
                              The gargoyle of the title is in one blue, with white eyes and teeth
 24   E0738438   2026-12-29   world map: the stones, idols and the crater that stand on grass keep its colour
                              everywhere and while Firebrand walks; in build 23 they were orange on light
                              squares after the first road
 25   A5E35E98   2026-12-29   Firebrand's wings: no part of them is filled with blue any more, the outline and the
                              lines where they fold are blue and the inside is black (wish of the tester);
                              holding on to a wall, four wing parts of the original that were black and could
                              not be seen before a black background have a blue border: below his face,
                              between head and raised arm, under the arm, behind his feet; the field with the
                              crater that the story shows: the crater on grass, not on a light square; the
                              cave with the sinking sand: no pale blue strip over the sand while it fades in
 26   B880F705   2026-12-30   the same colours as the native version (Firebrand ReComp), by wish of the tester:
                              the caves have a dark brown floor between their brown walls, and their
                              boulders no box of paving round them; a stone that falls out of a bridge
                              keeps the bridge's greys (it turned light grey and white); the five trees
                              round the well of the first town stand on its paving, not on squares of
                              grass; the gravestones have no loose orange dots round them
 27   5D7A044B   2026-12-30   a slope that has a wall beside it shows that wall behind it and no black
                              triangle (wish of the tester, as the native version): three slopes of the
                              burning city before its grey wall, the eight ramps of the fifth stage before
                              its blue-green wall. A small black corner is left at two edges of each
                              slope, where a tile would need five colours
 28   F53FB075   2026-12-30   Firebrand is red all over again, wings and all (wish of the tester, who chose
                              it from a sheet of all his poses; as the native version): the original's own
                              drawing in his three reds, without the light line round him. His wings were
                              blue from build 2 to 27
