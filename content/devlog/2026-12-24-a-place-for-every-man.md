---
title: A place for every man
date: 2026-12-24
image: assets/img/place_trench-md.jpg
summary: Five test builds since the last post, 20 to 24. Squads fill a trench before anyone stands outside it, machine-gun fire stops an advance, a squad can lengthen its own trench, and guns have real magazines. Also what is still wrong.
---
The last post ended at test build 19. This one covers builds **20 to 24**, from 21 to 24 December. Build 23 holds the first answers to a play-test on 22 December, and build 24 the bigger ones.

**Nobody has played build 24 by hand yet.** The numbers in this post come from staged tests and from battles the computer played against itself, mostly one run each.

The picture at the top is build 24, staged: a British squad at a short trench. Five men have a place in it, and the three left over wait behind it. The test holds everybody in the aiming pose: nobody is firing, and the men behind are not shooting through their mates.

## New

**A place for every man** (build 24). A squad on Hold now fills every free place in a trench, foxhole, machine-gun nest or wall first. Men left over wait behind the work (at a wall, beside its two ends first), and when a man in it falls, one of them takes his place. In a staged test of 52 cases, 84 men stood on a bank or in front of their cover under the old rule. Under the new one, none did.

![Twelve men, a trench with seven places. Before: four stand on the front bank and one on the rear one. After: five wait behind it. The frames are from an earlier developer build, which draws the men without a place with empty hands and their arms held out. In build 24 a waiting man carries his rifle.](assets/img/place_ba-lg.jpg)

**Lengthen a trench** (build 24). Select infantry sitting in a finished trench and press **Lengthen** on their card, or right-click the trench. It costs 1 supply a place and needs no engineers. A squad on Hold with a man left over digs the missing places by itself and tells you the price. If everybody already has a place, your order digs four more, and the four men nearest that end climb out to dig them. The digging they do by themselves can be switched off: Dispatches, Standing orders, the last row.

![Build 24: a squad of eight in a trench with seven places digs two more by itself, for 2 supplies. Still wrong: a plank wall is left standing across the pit where the pieces meet. The dashed box with the arrow is only the mark of the squad's order.](assets/img/place_lengthen-lg.jpg)

**A new weapon hold** (build 24, a look only). The hands sit apart on the rifle, the body is turned to the target, the arms are a little longer, and in a trench the gun lies over the sandbags. **F12** flips between the new and the old look while you play. From behind, in a trench, you will hardly see the difference. Look from the front or the side, at men in the open.

**Man the MG nest** (build 23). Right-click a finished nest with a machine-gun team selected, and the gunner and his assistant take its two places.

**Real places** (builds 20 and 21). A battle is set in one of ten areas of 1944, among them Saint-Lô, Bastogne, Arnhem, Debrecen and Cassino. Objectives, stations and bridges carry real names from there, and the setup screen says where you are. The names are real; the maps are not copies of the real ground.

**A pause button** (build 22) on the top bar. The P key did this before. While paused you can move the camera and give orders. Single player only.

## Changed rules

**Fire pins** (build 24). A squad walking at a machine gun first slows down (**UNDER FIRE**), then stops and will not advance (**PINNED**). The card says what helps: smoke, killing the gun, or falling back. In our test a squad used to walk right onto the gun, 20 times out of 20. Now it never did, in 20 tries.

![Build 24: a pinned squad, with the red mark and the advice on its card. The enemy gun is outside the picture. The men stand upright because the game has no lying-down pose yet.](assets/img/place_pinned-lg.jpg)

**Losses break a squad, not noise** (builds 23 and 24). Fire alone shakes a squad but no longer breaks it. It breaks when men die.

**Hold fast** (build 24). A squad on Hold in a trench, foxhole, nest or pillbox does not break. Under heavy fire it goes **HEADS DOWN** and fires at half rate. It ends when the work is destroyed, too few men are left in it, or the ammunition and grenades are gone.

**Fall back is short** (build 24). **F** takes a squad back 25 metres at a time, to the first cover out of the fire. The long walk is still there: "Fall back to HQ" on the right-click menu.

**Guns run out** (build 23). Every towed gun, anti-aircraft gun and anti-aircraft vehicle has a real magazine, and in a normal battle yours fill only near supply: an HQ, a stocked warehouse or a linked command post.

**Artillery fires slower** (build 23). A 10.5 cm howitzer reloads in 10 seconds instead of 6, and the pauses between automatic barrages are longer. By our arithmetic that is about a third of the old fire.

**Cheaper works, softer losses** (build 23):

- a piece of trench costs 10 supplies instead of 25
- a command post costs 80 instead of 120, and it now works as a forward ammunition point
- bombs do half damage to earthworks
- when a house collapses on a command post, workshop or warehouse, half its price comes back

**Tanks against infantry** (builds 23 and 24). A tank's machine guns reach 34 metres instead of 26 and hit harder. Against men in houses the old numbers stand. The guns now have belts, which refill quickly only near supply. Men who are dug in count double when a squad decides whether to attack.

## Fixed

- **The hold line.** A line drawn with the right button could leave your men facing away from the enemy. Now they face him.
- **Thousands of shots.** A tester's 40 mm gun showed more than 3,000 shots left. That was never a stock in the gun: the card divided the whole side's munitions by the price of one shot. It now shows the gun's own magazine.
- **The range view.** On hills the rings under **R** were drawn at the old flat level, up to 9 metres away from a mortar on high ground. Now they lie on the land, move with the unit and use the battle's own numbers. A mortar also shows how far its shells can scatter.
- **The last man in a house** holds out for less long. Your men go in after him through the doorways, also on the top floor of a tall house.
- **On a slope**, men in a trench fire over the bank. The last post listed that as wrong.
- **Hills.** Houses stand on even grass banks, a vehicle dug in on a slope lies in the slope, and the golden high ground is now green, with a pale yellow tint left on some slopes.

![Build 24: R held for a Sherman, zoomed far out. The dashed ring is for men in houses.](assets/img/place_ranges-lg.jpg)

![Build 21, High hills: houses on even grass banks. Still wrong: the shaded slope at the right looks khaki, not green.](assets/img/place_village-lg.jpg)

## Still wrong in build 24

- **Fire does not open a held trench.** Machine gun, bombs and smoke, then an assault: the line fell in 0 of 15 staged tries, and the attackers lost 30 to 60 percent. The game's own help page (F1) says this is how a line is opened. That page is wrong.
- **Fall back can do nothing.** When the way home leads through the fire, the squad stays where it is. That happened in 3 of 10 staged tries.
- **Pinned men stand upright.** There is no lying-down pose yet. Men waiting behind a full trench stand too, and they are not in cover.
- **Not every man is where he should be.** A man can still take cover in front of his squad's own trench, or stand 6 metres away from his squad.
- **HEADS DOWN does not show on the men**, only on the card and the mark.
- **A lengthened trench** has a plank wall across the pit at the joint.
- **The Hungarian machine gun's** magazine goes through the gunner's forearm.
- **Hills are still scenery.** A slope slows nobody and a crest hides nothing. They also cost frame rate, on High a window can still face earth, and on a few maps vehicles cannot reach an objective.
- **The online lobby server has not been updated.** If the host's link drops in a battle played through the lobby, the battle still ends for everybody.

**Asked for, not in:** men riding in halftracks, a supply lorry, and a model for the flamethrower.

## What we would like you to try

- Walk a squad at a set machine gun. Do you see why it stops, and what gets it moving again?
- Press F with that squad, from several places. How often does nothing happen?
- Lengthen a trench again and again towards a house the enemy holds. Nothing limits that today, and nobody has tried it. Does it make the house too easy to take?
- Storm a held house. Is it easier or harder than before? We have not been able to prove that it is no easier.
- Press F12 close to your men, in the open and from the front or the side. Which weapon hold do you like better?

## Where to get it

Test builds are posted in the [Discord](https://discord.gg/7SDqVMBS3U). Build 24 goes up in #test-builds when it is ready to hand out. Each build plays online only with the same build, so 24 cannot join 23.
