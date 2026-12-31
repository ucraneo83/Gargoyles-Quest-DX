# Gargoyle's Quest DX - testing guide

Build 28, CRC32 F53FB075, 2026-12-30. File: `Gargoyle's Quest DX.gbc`.

The 1990 Game Boy game in colour for the Game Boy Color, with the palettes of its NES sequel. New are the colours and an autosave; levels, music, controls, difficulty and passwords are the original's.

## How to run it
Any Game Boy Color emulator (or a flash cartridge). If the picture is grey, the emulator is in Game Boy mode: set it to Game Boy Color or automatic.

The game saves by itself (see below); its passwords and the emulator's save states work too. Save states of another build may show old colours until the next screen loads.

## Passwords to start later
Title screen, PASSWORD. Made with the game's own rules for testing, one for each of the four parts of the story:

| Part | Password | Level (jump, wing, life) | Vials |
|---|---|---|---|
| 1 | HL9P-DM6B | 2 1 2 | 8 |
| 2 | HZT6-JHBQ | 2 1 2 | 16 |
| 3 | PEY6-IZCF | 3 3 3 | 24 |
| 4 | GFM9-7QVC | see LVL | 32 |

They hold only what the story requires by then, so somebody may speak of a thing that has not happened in your game.

## New in build 28
- **Firebrand is red all over again**, his wings too: the original's own drawing in black and two reds. The light line the original has round him is still gone, as it has been since build 15. Nothing of him is blue any more.
- Look at him standing, walking, jumping, flying, hovering, shooting, and holding on to a wall, still and spitting fire: in every pose he should look as on the old Game Boy, only red. Tell us of a loose light dot beside him or of a dot missing at his edge, and in which pose.
- Not changed: his figure on the world map and in the towns, the small one in the pause panel, his shots.
- The save of build 27 goes on working.

## New in build 27
- **Slopes before a wall:** where a wall stands beside a slope, the wall goes on behind the slope. Until build 26 the empty half of the slope's square was a black triangle. Look at the first stage: the two slopes a few steps to the right of the start and one higher up, further on (all before the grey wall with the windows); and at the fifth stage: the stair of eight ramps before the blue-green wall.
- Known: at two edges of each of these slopes a small corner is still black (16 dots of the wall in the city, 12 in the fifth stage). A Game Boy Color tile has four colours; there the rock needs all of them.
- One slope of the first stage, lower down and further right, has the night beside it and no wall: its half is black, as before.
- The save of build 26 goes on working.

## New in build 26
So that this version and the native one (Firebrand ReComp) show the same colours:
- **Caves** (the king's cave and the cave with the hatch): the floor, its edge and the hatch are dark brown; the walls are brown as before. Floor and walls had the same orange brown.
- **Boulders in the caves:** the cave's floor shows round each boulder. They stood in a light box of paving.
- **Bridges** (first stage and the six roads): a stone that falls out of a bridge keeps the two greys it had in the bridge. It turned light grey and white. Known: while the picture fades, a stone that is falling just then is pale teal for a moment.
- **The well of the first town:** the five trees round it stand on the paving of the square. They stood on squares of grass. The other trees of the towns are unchanged.
- **Gravestones:** the loose orange dots round each stone are gone. One dot under the stone's left foot is still there.
- Not changed, and as in build 25: an explosion can show one picture in red instead of orange; the fire in the windows of the sixth stage is now and then one picture late.
- The save of build 25 goes on working.

## New in build 25
- **Firebrand's wings:** no part of a wing is filled with blue any more. The outline and the lines where the wings fold are blue, the inside is black. Look at him flying (the inner part of the open wings), walking (the top of the folded wing) and spitting fire at a wall (the wing below him).
- **Holding on to a wall:** four wing parts that the original draws in black could not be seen before a black background. They have a blue border now: the tip below his face, between his head and the raised arm, under the arm, and behind his feet. The arm is unchanged, dot for dot.
- **The field with the crater** (late in the story, with the word DESTITUTION): the crater stands on grass, not on a light square. The game loads the world map under a 25th number there, which build 24 did not cover.
- **Cave with the sinking sand:** the strip over the sand is as dark as the cave in every picture; it was pale blue for a moment while the picture faded in.
- The save of build 24 goes on working.

## New in build 24
- **World map:** the stones, idols and the crater that stand on grass have its colour everywhere, also while Firebrand walks. In build 23 they turned orange on light squares after the first road.
- The save of build 23 goes on working.

## New in build 23
- **Stages 2 and 4:** the worn spots in the far wall have the colour of the wall. They were orange blocks and looked like solid rock, but Firebrand flies past them.
- **Stage 4:** the dark bricks beside the spikes, over the way down, have the colour of the wall as well. They were yellow-green.
- **Towns and rooms:** a hole has the colour of the roof or the floor it is in (they were white squares), and the gravestones stand on grass.
- **World map:** stones, idols and craters have the colour of the ground around them, the field round the last castle is even (it was chequered), and two stray squares in the sand are gone.
- **Title:** the gargoyle is one blue from wing to foot (his lower half was darker), and his eyes and teeth are white (they were black).
- The save of build 22 goes on working.

## New in build 22
A script played the whole game with the buttons alone, from power-on to the end (91 minutes), and all of it was looked at. It found three things, corrected here:
- **Ending:** the last name reads FIREBRAND. Its E and D were bits of stone since build 16.
- **Stage 4, the cave with the sinking sand:** the strip over the sand is black as the cave. It was blue, so that the sand looked like water.
- **Bymon's secret passage** (upper right corner of his room, after the Candle of Darkness) is brown rock like Majorita's cave. It was pink. The floor of his room is light orange now.
- The save of build 21 goes on working.

## New in build 21
- **Pause panel:** the small Firebrand beside the number of lives can be recognised. His lines shone and his body was black holes; now his body is red and his lines are black, as in the original. Nothing else has changed.
- The save of build 20 goes on working.

## New in build 20
- **Enemies, bosses and townspeople:** 164 light dots inside their black outline are back. They went away by mistake in build 15, with the light line round the characters. Look at the front ribs of the stage 3 boss's wings and his fingertips, the stripe on the fly's body, the small blue winged enemy's foot and wing tips. The light line itself stays away.
- **The file has a new name,** `Gargoyle's Quest DX.gbc` (it was `gargoyles-quest-dx.gbc`). Emulators find a save by the game's name: rename yours too, for example `gargoyles-quest-dx.srm` to `Gargoyle's Quest DX.srm`. Then the save of build 19 goes on working.

## New in build 19
- **Lava:** the ground that costs two points of life at one touch looks like it, red and orange and moving. It was purple on the roads, and blue like ice in two other stages. It always hurt; only the colours are new.
- **Bridge stones over the lava** on the first roads are grey, as everywhere else, and no bridge has a black outline any more. They had the spikes' pink since build 16. They do not carry you, in the original neither.
- The save of build 18 goes on working.

## New in build 18
- **START and PASSWORD with an autosave there** ask first: YOUR AUTOSAVE WILL BE ERASED, NO or YES. NO is chosen at the beginning; START or A answers, B goes back. The save is still there until the new game's first change of place, so switching off before that keeps it.
- **Slopes** in the second and fifth stage can be walked on and look like the ground now; they had the spikes' colours. What has these colours in a stage hurts.
- **Holding on to a wall:** the raised arm is the original's, dot for dot: two dots shorter than in build 17, bent down to his shoulder, with the bracelet between two thin black lines. When he spits fire there, the wing below him has the original's form, two dark lines between its fingers and a dark border. His hand and foot lie flat on the wall, whole and with their black lines, as in the original.
- **On the map, walking sideways:** no light dots between his leg and his wing.
- The save of build 17 goes on working.

## New in build 17
- **Firebrand's arms** have the light and the dark red in every animation, as the two greys of the original. Standing, walking and shooting, the arm beside his folded wing was one dark red.
- **His folded wing** is a sprite of its own behind that arm now. Please look at it where many enemies are on the screen: on a very full line its lower part may be missing for a moment, never an enemy.
- **On a wall** his raised arm goes sideways from his head to his hand, clinging and spitting fire. Before a black sky it was two loose blocks.
- The save of build 16 goes on working. Start from power-on: a save state of an older build brings its old pictures back.

## New in build 16
- **Stone bridge** (the road with the blue-purple sky, and the burning city): grey stones with the sky of the stage round and below them. It had a white outline on a black block.
- **Holding on to a wall:** the raised arm has the light and the dark red of the rest of him; what is seen below it is black. His hand and foot end at the wall; until build 15 loose dots of them lay on the rock.
- **Standing, walking, shooting:** no black dot hangs below the tip of his folded wing (seen only before a sky that is not black). In the longest step no blue line at his hip, and the foot behind has both reds.
- The save of build 15 goes on working.

## New in build 15
- **Enemies, bosses, townspeople and Firebrand on the map** no longer have a light line round them (the "trail" on their backs). Please look for a character that is hard to see now, or that lacks a piece. Shots, sparks and explosions keep it one shade darker, so that they are seen as well as before.
- **Firebrand's legs** are the original's again in every pose, with a band round each ankle like the bracelets on his arms (build 14 had filled them with red). Only the light line outside him is gone, and the loose dots at hip and arm.
- **Holding on to a wall:** what stands up behind his head is his raised arm with the bracelets, as in the original (build 14 had a big wing there).
- **Spitting fire at a wall:** the black shape below Firebrand is his other wing; it has the colour of his wings now.
- **Townspeople** keep their colour when they turn to you: the ghosts stay white, the guards blue, the horned ones pink.
- **Second stage:** the insect is pink when it flies too, as when it crawls.
- **Boss of the third stage:** his wings are blue all the time (they changed to purple at every other flap). **Boss of the fourth stage:** all blue, no green part.
- **After GAME OVER** the small arrow in the next conversation (press A to go on) can be seen; it was black on black since build 11.
- **Pickups** (heart, jar, vial, extra life) have a dark red edge instead of a bright line round them; their size stays the same.
- **Status bar and pause panel:** the life dots, the pictures of the shots and the small Firebrand are red only; they had an orange edge and orange specks.
- **Title screen:** when it flashes, the logo is one picture; its three parts had different colours, with a frame round the lower one.
- **Last boss:** his right thigh is gold like the rest of him (it was green), also in the ending. Second stage, second half: four tiles of the background that were green by the same mistake.
- **Map:** the grey shadow at the right of the building, the statue and the caves is gone.
- The save of build 14 goes on working.

## New in build 14
- **Autosave.** Leave a stage, a town, a room or a battle of the map, switch off, switch on: CONTINUE stands on the title screen and brings you back to the place you had just reached, with vials, items, lives and deeds. Please try it in many places, and after bosses.
  - It does not save on entering a stage, nor after losing all lives: CONTINUE then takes you to before that stage.
  - There is one save. A new game replaces it at its first save, not at once.
  - RetroArch writes the save when the content is closed (Close Content), or every few seconds with Settings > Saving > SaveRAM Autosave Interval. If the app is simply killed the save may be lost. This is the emulator, not the game.
- **Title menu:** START on the left, PASSWORD on the right, CONTINUE below them once there is a save. Left and right change between the first two, down goes to CONTINUE, SELECT goes round.
- **Firebrand:** the loose red dots behind his head, behind his legs and between them are gone and his legs are solid, in every pose. On a wall his folded wing is there again, beside the wall and not over it.
- **Burning city, second half:** the pale yellow blocks under the ceiling are grey like the wall below them.

## New in build 13
- Burning city only: Firebrand's wings are a little lighter, so that they stand out from the grey bricks.
- Ending, last scene: after the lightning the box is black with FIREBRAND in white, as the names of the bosses, and the city keeps its colours.

## New in build 12
- Status bar: lost life is a white ring, full life a red dot.
- Pause panel: the pictures of the four shots are red like the shots themselves, and Firebrand's has no blue in it.
- Firebrand's wings: what was black in them is dark blue now and their light lines are black. Look at them standing, walking, shooting and flying.

## New in build 11
- Menus: the arrow in TALK / USE / LVL / CHK, all numbers of the level and item screen, the arrow and the block of the password screen, and the arrows of the dialogue boxes (go on, YES / NO), and the square round the chosen shot in the pause panel can be seen. They were black on black in every build before.
- Pause panel: the icon has its own colours from the first moment.
- The ending, after the last boss: the story and the last page are white paper with brown letters, every boss appears in the colours of his own place, and the burning city is grey with fire in its windows. Until build 10 all of it had the colours of the last boss's room; the tests had never reached it.
- Title screen: when it flashes (every few seconds) the letters have no grey boxes behind them.
- READY and GAME OVER are white letters on black. READY used to blink as a white bar.
- When a scene fades to white or back, spikes before an open sky no longer get a dark or green box behind them. Look at the end of a battle in the cliff caves of the map.

## New in build 10
- Characters that overlap no longer flicker through each other, in every stage. Firebrand is in front. When a screen line is overfull (more than ten sprites) they still take turns, as in the original: please report places where that is strong.
- Holding on to a wall, still or shooting: the loose dots beside Firebrand are gone; a hand and a foot hold the wall.

## New in build 9
- Firebrand's wings are a quiet slate blue, not pale blue.
- No red lines or dots on the wings when he flies, walks or shoots.
- Holding on to a wall he is all red: no blue dots on the wall.
- Burning city, on top of the dead tree: nothing blinks at his feet and no grey dots.

## New in build 8
- The fire in the windows moves, in the burning city and in the sixth stage. This is an addition: the original's stands still.

## New in build 7
- Story and ending pages: white paper with dark brown letters.
- Firebrand has no blue dots on his shoulder when he stands or walks.
- The holes the flame skulls come out of have grey dots, not yellow ones, so they no longer blink under his feet.
- Burning city: the branches of the dead trees have the colours of the trunk.
- No stray dots around trees (stages and towns) and around the mountains, trees, skulls and statues of the map.

## New in build 6
- Third stage: the stray pink dots around the spikes are gone, and the spikes at the foot of the mountains stand before blue instead of black.

## New in build 5
- Spikes before an open sky no longer have a black box behind them: the cliff caves, the third stage (five places on the rocks and the pillar) and the lit water of the sixth stage. Spikes in dark places keep the dark background.

## New in build 4
- Story and ending pages: the margin, the torn edge and the folded corner at the top right are one paper colour.
- Title screen: the small letters are white with grey, not red.
- Burning city (first stage): the building is grey like its windows. The slopes no longer have pale triangles, and the window frames no orange crumbs (also in the sixth stage).
- Every boss was filmed dying: no wrong colours found.

## What to look for
1. A block, enemy or person whose colour does not fit the place.
2. One character in two colours that do not belong together. Firebrand is meant to be red all over, wings too (since build 28).
3. Bosses while they are hit or change attack.
4. Wrong colours for a moment when an area scrolls in, a door opens or a conversation box closes.
5. Text or status bar that is hard to read.
6. Anything that plays differently from the original.

Useful report: a screenshot, the place (or the password), and what you did just before.

## Decisions to give an opinion on
- Skies are dark and text is white on black, as in the sequel; only the story and ending pages are white paper. The original has white skies.
- Changes of screen still fade to white, as in the original.

## Checked by machine
| Check | Result |
|---|---|
| 82 scenes entered directly, random play: palette of every visible background cell | no wrong cell |
| The same scenes: video writes at a time a real console forbids | none |
| Natural play from power-on: opening, first stage and back to the village, 4 random players each build | no wrong cell, no forbidden write |
| Firebrand in every picture of his animations, and 45,771 sprites of his in play at all four shot levels and on a wall | every tile dot for dot the chosen drawing, in his red palette |
| Overlapping characters that trade places, 556,000 pictures of all stages and arenas | in 2,575 pictures; build 9 10,030, the original 7,668 |
| Towns, rooms and world map, 204,000 pictures of walking and talking | no flicker |
| 130 changes of screen (doors, battles, defeat), and fades with spikes before the sky | no stray picture, no wrong colour |
| Sprites that vanish into what is behind them, 540,000 pictures of stages, arenas, towns, menus, pause and ending | none; build 10 has the arrows, numbers and square |
| 172 conversations and the exchange of vials, beside the original | same texts, no hidden arrow or number |
| Eight correct passwords, two for each part of the story, typed in | accepted; same place, items and numbers as the original |
| All four shots against enemies, walls, stone that Buster breaks and spikes the Claw holds on to, beside the original | same course, no wrong colour |
| Opening, title, password entry, defeat and game over, and the whole ending, 22,000 pictures | no wrong cell, tile sets in the right order, moves as the original |
| Holding on to the dead tree from both sides, still and shooting; standing on top of it | all red, no blue; the picture stands still |
| Flight past every enemy of 13 stages and every arena: poses with mixed colours (148 poses) | none; build 2 has 10 |
| The same flight, last boss room included: 9,098 screens of background | no wrong cell |
| 14 bosses and arena enemies killed by Firebrand's shots, beside the original | same course, no mixed colours |
| Story and title pages, 1,950 screens | no wrong cell |
| Spikes before the sky, 50,000 frames of flights around them | right from every side |
| Fire in the windows, 1,200 frames in each stage that has it | pictures in order, nothing moves elsewhere |
| The windows while READY stands, 100 pictures in each of the two stages | no empty quarter |
| Stones falling out of the bridges of the first stage and of three roads | the bridge's two greys; in the ending the boss keeps his colours |
| Caves, boulders, gravestones and the trees round the first town's well, as the game draws them | dark brown floor, no box round a boulder, no loose dots, trees on paving |
| Slopes before a wall: every dot, on flights past the four slopes of the first stage and the eight ramps of the fifth | the wall in the slope's first tile, black corners in the next two, the slope beside the night black |
| The whole recorded play in build 26 and build 27 side by side, 326,229 pictures | they differ only at those slopes and ramps |
| The same in build 27 and build 28 | they differ only where Firebrand himself is drawn; the game ends in the same state |
| Autosave: 18 saves made in play (doors, battles), each continued on a second machine; a save cut off, a spoilt one, a defeat; colour and grey | same place, same spot, same items and music; the save before is used |
| Autosave after every boss (14 bosses, 15 fights entered from towns, rooms, the map and stages): beaten, left, switched off, continued | same place, spot, items and story; the vials won are there once |
| Autosave in Mesen: read, continued, saved again, continued again | right |
| Fringe: every enemy, arena, town and room (83 places, 152 poses) | no tile shown with it |
| Firebrand's 25 pictures: loose bits; anklets | none; in every pose |
| 195 townspeople talked to from every side | none changes colour |
| Bosses at the end of the third and fourth stage, fought for the first time by a test | one colour, no fringe |
| Speed: the same inputs on build 16 and 17, six stages | the same in every picture |
| Question before a new game: every button, NO, B, YES, for START and PASSWORD; no save, CONTINUE; colour and grey | as described; save whole |
| Blocks of all stages (160): the spikes' colours on those that hurt, and on no other | no wrong one |
| Lava on the roads and in both other stages, every step of its movement; the same tiles in stages 1 and 3 | lava only where it hurts |
| Stone bridges in both stages: outline, stones, sky round and below | as they should be |
| Autosave at the end of every stage (five ways out) | same place, spot, items, story and words |
| Autosave from the last boss to THE END: continued from both saves on the way, after a defeat by him, and after THE END | the ending comes, as when played through |
| Mesen, opening and first stage | same colours |
| Game Boy switched on with $FF or with random values in all of its work memory, 11 minutes of play | the same play and the same pictures as with empty memory |
| mGBA core of RetroArch (Linux): the whole play of 91 minutes on build 25, one picture in 100 beside the test emulator | 3,260 of 3,262 the same; of the other two, the one looked at differs only in the movement of one creature; saved 90 times, CONTINUE right |
| Mesen: 62 minutes of that play (the time given to the run), a sample every 100 pictures | the same place, position and life in 2,224 of 2,225 samples; the 1,151 still pictures the same but for Mesen's own colour table; moving pictures could not be compared, Mesen blends two pictures into one |
| The original game given the same buttons by the game's own clock, all 323,531 steps to the ending; build 25 in colour and in grey beside it | the same place, position, life, items and story memory at every step; of the work memory only the sprite list, the tile buffers, leftovers below the stack, one fade value and the music's position differ |
| All 47 things to pick up in the stages, each taken in its own place, beside the original | the same gain, no wrong colour |
| The test emulator after a correction (an interrupt comes one instruction after EI, as on the console; until build 24's tests two): the whole play again | the same play, no wrong picture |
| On a grey Game Boy, against the original | same, but for shifts of one or two frames now and then, and two blocks of ground on the world map (grass there is sand now; hardly to be told apart in grey) |
| Sound, beside the original: the opening and 16 maps and towns, every command to the sound chip | same commands in the same order |
| Sound in 18 stages, beside the original | music the same; effects fall on a slightly different moment of the song, as loading takes a little less time |
| The ways the 91 minutes left out, by script: four roads and the desert cave walked back, and the one random fight never met | all passed |
| World map under all its 25 numbers, random walks | every stone, idol and crater in the colour of its ground |
| Sound over a play of 91 minutes | nothing but the game's own sound program writes to the sound chip or its memory |

## Not checked
- A real Game Boy Color.
- A complete play by a person (a script played it from start to end).
- The sound by ear.
- The dead ends inside the stages, for hidden items.
- Five object types that the flight does not meet (01, 02, 04, 14, 34) do appear in the script's play: sand creature, falling bone bridge, a part of the haunted tree, star, lightning. One picture of each was looked at, not every movement.
