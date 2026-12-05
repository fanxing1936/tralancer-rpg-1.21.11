# 七根罪柱碎裂（at 坑心）
particle minecraft:block{block_state:"minecraft:amethyst_block"} ~0 ~3.5 ~-18 0.7 3 0.7 0.2 120 force @a[distance=..200]
particle minecraft:block{block_state:"minecraft:polished_blackstone_bricks"} ~0 ~3.5 ~-18 0.7 3 0.7 0.2 60 force @a[distance=..200]
particle minecraft:block{block_state:"minecraft:amethyst_block"} ~14.07 ~3.5 ~-11.22 0.7 3 0.7 0.2 120 force @a[distance=..200]
particle minecraft:block{block_state:"minecraft:polished_blackstone_bricks"} ~14.07 ~3.5 ~-11.22 0.7 3 0.7 0.2 60 force @a[distance=..200]
particle minecraft:block{block_state:"minecraft:amethyst_block"} ~17.55 ~3.5 ~4.01 0.7 3 0.7 0.2 120 force @a[distance=..200]
particle minecraft:block{block_state:"minecraft:polished_blackstone_bricks"} ~17.55 ~3.5 ~4.01 0.7 3 0.7 0.2 60 force @a[distance=..200]
particle minecraft:block{block_state:"minecraft:amethyst_block"} ~7.81 ~3.5 ~16.22 0.7 3 0.7 0.2 120 force @a[distance=..200]
particle minecraft:block{block_state:"minecraft:polished_blackstone_bricks"} ~7.81 ~3.5 ~16.22 0.7 3 0.7 0.2 60 force @a[distance=..200]
particle minecraft:block{block_state:"minecraft:amethyst_block"} ~-7.81 ~3.5 ~16.22 0.7 3 0.7 0.2 120 force @a[distance=..200]
particle minecraft:block{block_state:"minecraft:polished_blackstone_bricks"} ~-7.81 ~3.5 ~16.22 0.7 3 0.7 0.2 60 force @a[distance=..200]
particle minecraft:block{block_state:"minecraft:amethyst_block"} ~-17.55 ~3.5 ~4.01 0.7 3 0.7 0.2 120 force @a[distance=..200]
particle minecraft:block{block_state:"minecraft:polished_blackstone_bricks"} ~-17.55 ~3.5 ~4.01 0.7 3 0.7 0.2 60 force @a[distance=..200]
particle minecraft:block{block_state:"minecraft:amethyst_block"} ~-14.07 ~3.5 ~-11.22 0.7 3 0.7 0.2 120 force @a[distance=..200]
particle minecraft:block{block_state:"minecraft:polished_blackstone_bricks"} ~-14.07 ~3.5 ~-11.22 0.7 3 0.7 0.2 60 force @a[distance=..200]
function rpg:lufinal/pillars/remove
playsound minecraft:block.amethyst_block.break hostile @a[distance=..160,gamemode=!spectator] ~ ~ ~ 2 0.6
playsound minecraft:entity.generic.explode hostile @a[distance=..160,gamemode=!spectator] ~ ~ ~ 1 0.6
