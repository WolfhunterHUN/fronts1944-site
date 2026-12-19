---
title: The ground rises
date: 2026-12-19
image: assets/img/hills_low_view-md.jpg
summary: The battlefield is getting real hills. The first try was thrown away, the new land is built and drawn in the game, and a first test build with hills is being put together. Also: a fix for the online battle nobody could rejoin, and seven entrenching tools.
---
The last post ended with a hole in the ground. This one is about the ground itself. Until now every map in FRONTS 1944 has been flat as a table, and that is changing.

The picture at the top is the game's own frame from the low view: a hill above a river valley. It is work in progress. The houses are hidden in these pictures, because they are not fitted to the slopes yet, and a few trees are still drawn half see-through. More on that below.

## First, two test builds

**Test build 12** (17 December) fixed two faults that testers met in build 11. Men could end up standing inside a tank that drove into their scrape, and a squad told to turn did not always look the way it was told. It was played online the same evening.

**That evening one online battle dropped, and nobody could get back in.** The cause is found: the connection of the player who hosted the battle to our relay server was cut, and the room closed with it. The game's half of the fix is built and is in **test build 13** (18 December). The other half is an update of the online lobby, and that is not live yet. Until it is, the fix is not complete.

## The first try at hills, thrown away

The first idea was small: keep the map flat and stand solid ridges on it that nobody climbs. It was built, and in the game it looked like this:

![The first try, dropped the same day: a ridge as a row of grey blocks on a flat map.](assets/img/ridges_dropped-lg.jpg)

Unnatural, and frankly ugly. It was dropped the same day.

## The new direction: the whole map is land

Instead, the whole battlefield becomes real terrain. Before any code, concept pictures were made of what it should look like:

![Concept, a target for the look and not the game: rolling hills, a river in its valley, a village on the slope.](assets/img/hills_concept-lg.jpg)

What the design sets:

- **A height field over the whole map**, made with the map from its seed. Every map stays mirrored, so both sides get the same land.
- **A few real heights, the rest gentle.** Each map has a limited number of high features, from two to six by its size, so it looks like countryside and not a field of bumps.
- **The river lies in a valley.** Roads follow the land.
- **The railway runs at a steady height**: grades of at most 3 %, never buried in a hillside, and level stations. It comes down its own wide, shallow side valley.
- **Folds in the ground**: shallow gullies and hollows where infantry could hide.
- **The choice at battle setup**: Flat, or hills at Low, Medium or High. **Flat stays the default**, and a Flat map is exactly the game of today.

## What is built

The land generator and the land drawn in the game are **built**, on the development branch. Roads, fields, the railway, the river, its bridges and the trees all sit on the land.

From the high camera, hills are hard to read: the camera looks straight down at them. So the ground is shaded like a relief map, with light and shadow from the sun, darker hollows and valleys.

![A map with High hills, with the camera zoomed all the way out. The grey squares are villages: their houses are hidden until they are fitted to the slopes.](assets/img/hills_whole_map-lg.jpg)

Two things were checked on purpose. **A battle on a Flat map gives exactly the same result as before**, move for move. And hills cost some frame rate for now. Making them cheaper is a later job.

## What is in work

- **A first test build with hills** is being put together for the testers. In it the hills are scenery: climbing a slope and seeing over a crest do not change anything yet. Those rules come in a later build. There is no date yet.
- **Houses fitted to the slopes.** Each building stands level on its own floor, cut into the hill. Where the hill stands against a wall, that wall is blank, the door is on the low side, and there is no earth in the rooms.
- **Moving and seeing on slopes**: how men and vehicles climb, and how a crest hides what is behind it.
- **Woods, crops and the gullies dressed** on the slopes.

## A shovel for every man

Digging in is a big part of the game, so the men should have something to dig with. Every nation gets its own historic entrenching tool:

- **USA**: the M1943 folding shovel
- **United Kingdom**: the 1937 pattern pick-mattock
- **Soviet Union**: the small infantry spade
- **Germany**: the short straight spade
- **Japan**: the Type 98 small shovel
- **Italy**: the vanghetta
- **Hungary**: the 36M infantry spade

![Concept: the seven tools as concept pictures, not the game.](assets/img/shovels_concept-lg.jpg)

Concept pictures and 3D models of all seven exist, and so do the small versions made for the game. **None of them is in the game yet.**

## What is planned

- **Trenches and foxholes sunk into the ground**, with the earth heaped beside them, instead of standing on top of it.
- **Digging with the shovel.** Every soldier carries his tool, and a man who digs puts his rifle down and uses it.

## When you can play it

Hills come first in a test build, and test builds are posted in the [Discord](https://discord.gg/7SDqVMBS3U). That is also the place to say whether you want Low, Medium or High.
