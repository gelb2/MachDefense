# Why I added enemy air raids

<!-- language-nav:start -->
[한국어](../../public/enemy-air-raids.md) | [English](enemy-air-raids.md)
<!-- language-nav:end -->

This article follows the F-15 STOL/MTD. For the current Su-33 rules and how the two jets share a schedule, see [Enemy air raids](features.md#enemy-air-raids).

## Moonlight and Lux Lunae

The original game had an allied air strike. When I added enemy raids to MachDefense, we reused the allied aircraft’s flight and explosion effects. The enemy jets target my mechs. A red reticle shows where the cluster bombs will fall.

I gave the jets the Lux Lunae livery I used in my HeavyMach 1 restoration. I traveled around Korea by motorcycle in 2025. On roads without streetlights, I used the moonlight and my headlight to see the way. After that trip, moonlight took on a personal meaning for me. HeavyMach influenced my decision to become a developer, and Ace Combat 8 gave me a release to look forward to during a difficult period. Lux Lunae, Latin for “moonlight,” is an enemy squadron in that game. I brought its black and gold livery to the F-22, Su-57, and MiG-31 in the HeavyMach 1 restoration. [HeavyMach 1 restoration essay, “Why Lux Lunae?”](https://github.com/gelb2/HeavyMach/blob/e6be24957d8ca12db6c9e2846b41fee88c800fcc/docs/en/public/lux-lunae-intent-20261028.md)

## The F-15 STOL/MTD and candidate 09

I started with the F-15E as a reference and chose the experimental F-15 STOL/MTD with canards ahead of the main wings. I asked for a black airframe, gold stripes, and a gold canopy. Codex drew the canards and rectangular exhaust nozzles so they would show from above, and used the original allied aircraft as a reference for the shading and edges.

The early aircraft looked gray-green, and the gold faded at gameplay size. I chose design 09, where I could see the airframe shape, the black paint, and the gold details together. The upper surface still looked like stacked panels. We softened the shading to make it look like a painted aircraft and kept the approved outline and stripe placement. In v0.8.1, we halved the gold canopy’s length in the artwork and halved the aircraft’s on-screen width and height. [Design 09 and the size adjustment](../../../Art/EnemyAirStrike/README.md) · [Design comparisons (Korean)](../../research/enemy-airstrike-art-20261127.md)

## Gameplay comparison

Both shots show Stage 11 at 61.6 seconds, at the same screen size. The enemy jet entering from the upper left is half as wide and half as tall in v0.8.1. Select either image to see it at full size.

| v0.8 · Before | v0.8.1 · After |
| --- | --- |
| <a href="../../public/media/enemy-air-raids/enemy-air-raid-v0.8.png"><img src="../../public/media/enemy-air-raids/enemy-air-raid-v0.8.png" alt="Stage 11 at 61.6 seconds, showing the original enemy jet size" width="260"></a> | <a href="../../public/media/enemy-air-raids/enemy-air-raid-v0.8.1.png"><img src="../../public/media/enemy-air-raids/enemy-air-raid-v0.8.1.png" alt="Stage 11 at 61.6 seconds, showing the enemy jet at half the width and height" width="260"></a> |

## When the raids appear

The F-15 schedule applies to Stages 11 through 80. The first sortie is scheduled 60 seconds into battle. Later waves are scheduled 20 to 45 seconds apart. Each raid’s aircraft count was drawn in advance from one, two, or three with equal odds and stored in the schedule. When two or three jets arrive, they come one at a time, 1.5 seconds apart. In Stage 11, the second wave schedules one jet each at 81, 82.5, and 84 seconds. An F-15 launches at each scheduled time only if an allied mech is alive. Retrying a stage uses the same schedule. [Raid schedule by stage](../../../Resources/Tables/EnemyAirRaidSchedule.tsv)

Each jet targets the lead allied mech’s position at launch. The jet skips its turn if no allied mech is alive. Once the reticle appears, the cluster bombs fall at that marked spot even if the mech moves. Pausing stops the battle clock. The end of the battle cancels any remaining raids. [Combat code](../../../Sources/Core/Simulation/WorldCombat.cpp) · [Flight and scheduling code](../../../Sources/Core/Simulation/SpecialAttack.cpp)

## How damage is set per aircraft

I first set the damage so the weakest mech would keep at least half its health after taking every cluster bomb. I later raised the cap to 80%, then to 95%, and then to 125% of the weakest mech’s maximum health in v0.8.5. The game compares the maximum health of every fieldable combination of model, upgrade level, and equipment. The player’s current roster does not change the damage.

The lowest maximum health is currently 300 for `MachineGun_01`. One F-15 allocates 187 cluster-bomb damage in Stage 11 and 375 in Stage 80. The damage starts at half of 375, rises by a fixed amount per stage, and rounds down. For the weakest mech’s maximum health `H` and stage number `s`, the cap is `C = floor(125H / 100)` and the maximum damage per jet is `floor(C × (69 + s − 11) / 138)`.

The game divides each jet’s damage among ten cluster bombs and gives one extra point to each of the first few bombs until the remainder is used. Where the bombs land can reduce the damage. The cap applies to each jet individually. In later stages, one raid can destroy a mech with 300 HP. [Design and limits (Korean)](../../game-design.md#적-공습기) · [Cluster bomb collision tests](../../../Tests/WorldSpecialTests.cpp)
