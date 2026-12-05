# 收掉全部水晶
execute at @e[tag=rpg.luf.crys] run particle minecraft:block{block_state:"minecraft:amethyst_block"} ~ ~1.5 ~ 0.6 0.6 0.6 0.2 30 force @a[distance=..96]
execute at @e[tag=rpg.luf.crys,limit=1] run playsound minecraft:block.amethyst_block.break hostile @a[distance=..160,gamemode=!spectator] ~ ~ ~ 2 0.6
kill @e[tag=rpg.luf.crys]
