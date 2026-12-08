---
title: Seventeen notes from one evening
date: 2026-12-08
image: assets/img/train_black-md.jpg
summary: An online playtest evening left a list of seventeen points. Ten are fixed, command strength now moves only by objectives, the vehicles grew, and the stations got a real train.
---
On Sunday evening, 6 December, a test build was played online by the developer and friends. By the end of the night there was a list of seventeen points: orders that were not obeyed, things you could not see, a rule that felt wrong, and features the game should simply have. This post is about what happened to that list in the two days since.

Ten of the seventeen could be fixed at once, and they are fixed in the current test build. The other seven are bigger wishes. They are at the end of the post.

## Orders that are obeyed

**Tanks advance while they fight.** The first note of the list: a tank does not move forward when it is ordered to while it is fighting. A tank that met enemy armour about as strong as itself halted a second after every order to advance, and the player's order did not overrule that. Now a tank you send forward drives to the point and shoots on the move. If it cannot go, the ticker says why: tracks knocked out, no way there, or something in the way. In the staged test the old rule moved the tank 2.6 metres and left it standing for 44 seconds. With the fix it reached its point in 16 seconds.

**Any engineer can finish the job.** A work whose builders were pulled away could not be taken up again, and after 90 seconds it was gone. Now any engineer squad of your side, an ally's too, can be sent to a half-built work with a right-click. They carry on from where it stopped, and nothing is paid twice. Two squads on one work build it faster.

**Nobody shows his back to the enemy.** A squad sent to a wall, a hedge or a trench could end up on the enemy's side of its own cover. Men now take the sheltered side, and those without a target turn to face the enemy their squad knows of.

**Name the wall.** In a house, right-click the wall you want held. "Watch this wall" is the first row of the menu, and the men fill that wall's windows. "Move here" inside the house no longer walks them out of the door.

![A squad holds the wall it was told to hold. The green bar marks the named wall.](assets/img/wall_named-lg.jpg)

## Things you can now see

**Trees fade over your men.** A tree crown thins to a faint screen where it covers your own units, an ally's, or an enemy your side can see at that moment. A small circle under the mouse pointer clears as well. An enemy you cannot see never makes a crown fade, so a wood still hides what it hid before. The cost was measured, and it is smaller than the difference between two runs of the same scene. Settings > Trees brings the solid crowns back.

![The same squad under the same tree, before and after.](assets/img/trees_fade_ba-lg.jpg)

**Boards fold away.** AIR COMMAND and NAVY fold to a small tab at the edge of the screen. Folded, the air tab still shows how many planes are ready.

**Tooltips say what things are worth.** Point at a resource in the top bar to see what you earn a minute and from where. Point at an objective or your HQ to see what it gives. The Pack up button on an HQ now says what packing up does, and the award cards in the battle report keep their text inside the card.

## Command strength belongs to the objectives

This is the biggest change, and it came from the most pointed note of the evening: "we won but the enemy held more points".

Until now every loss cost its side command strength: a man 1, a gun 6, a vehicle 12, an HQ 50. A side could hold more of the map and still run dry first. That is gone. **No loss costs command strength any more**: not a man, a tank, an aircraft, a supply train or an HQ. The bar falls only for the side that holds fewer objectives, and when both hold the same number, nobody loses anything.

One test battle was replayed under both rules, the same battle move for move. Under the old rule the side that held more objectives lost 179 of its 1,000. Under the new rule it lost 1. The other side lost 403 where it had lost 588.

**Annihilation now means it.** That mode has no objectives to drain the bar, so until now it was decided by a count of losses. Now it ends only when one side has no units and no HQ left. In a ten-minute test battle 262 kills were counted and neither bar moved.

Two things are open. Battles are bound to last longer now, and nobody has measured by how much. And an Annihilation battle can drag on while one last squad hides. Both are on the list.

## Bigger vehicles

Beside the infantry figures the vehicles looked small, the scout cars most of all. Every land vehicle and towed gun is now 18 % bigger, in the picture and in the battle. The men, the aircraft, the ships and the buildings are as they were.

![The same Sherman on the same road from the same camera: the old size above, the new below.](assets/img/size_ba-lg.jpg)

It has a price, and that is not paid off yet. Bigger hulls catch on more. Over 22 test battles, vehicles stopped to untangle themselves 44 times, against 24 before, and hulls stood in house walls for 370 seconds in all, against 137. Nothing got stuck for good. Clearing that up is the next job on the vehicle rules.

## A train worth waiting for

The supply train was a simple one, and the boxes at the stations were small. Both were redrawn as concept art and then built as models. The train is now a green tank engine for the Allied sides or a black wartime engine for the Axis, with a flat wagon, an ammunition van and a troop coach. At the stations and depots there are large army crates and fuel drums. The black engine is the picture at the top of this post.

![The Allied engine in green.](assets/img/train_green-lg.jpg)

![Large crates and fuel drums on the platform.](assets/img/station_crates-lg.jpg)

## Marks that fit, and a low view

The marks on the ground were made for the old cube units. A soldier now leaves left and right boot prints instead of one square print. A tank leaves two treaded bands exactly under its own tracks, and they follow it round a curve. Armoured cars, lorries and towed guns leave tyre lines under their wheels. All 113 vehicle and gun models were measured for it.

![A Sherman turns in the snow. The bands sit under its tracks and follow the curve.](assets/img/track_marks-lg.jpg)

There is also a **low view** to try. Zoom in past the closest zoom, or press Home, and the camera drops down to look across the battlefield to the horizon. Selecting and ordering work as usual. It is a try-out: say in the Discord whether it should stay.

![The low view: across a village and its river to the horizon.](assets/img/low_view-lg.jpg)

## How it was checked

- **The same 22 test battles, before and after.** The fixes and the new vehicle size were each run through them, and the numbers in this post come from there.
- **Nothing else moved.** With the new rules switched off, the newest build replays the battles of the build before it move for move.
- **Two copies play together.** A host and a guest of the newest build fought two battles against each other and compared their state once a second: 701 checks, all equal, and the same command strength on both screens.
- **All 210 models load** in the build that was handed to the testers.

Still to try on the newest build: team games and the online lobby.

## The seven that are left

- **A fuller battle report**: figures for each player, with how they spent their resources, and totals for fun, such as buildings destroyed and the casualties of both sides.
- **A short fall back**: out of the fire, not all the way to the HQ.
- **One Replenish button** that sends a squad to heal, fill its ammunition and take replacements.
- **Wounded men treated on the spot** instead of being sent back.
- **Several airfields, and maps two to three times the largest of today.**
- **A real island sea for the Pacific**: islands in a large sea, with battleships, aircraft and land units.
- **Authentic place names.** The note was blunt: an objective called "Church" where no church stands breaks the spell. Places should mean something.

Proposals for all seven are being written now. Which comes first is partly up to the testers.

## When you can play it

It all comes with the next public release. Test builds are announced first in the [Discord](https://discord.gg/7SDqVMBS3U), which is also the place to say which of the seven you want first.
