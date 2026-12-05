execute if entity @e[type=minecraft:vindicator,tag=rpg.lub,tag=rpg.lu2f.morph] run return 0
execute if score #ripe_lord rpg_lub matches 2..7 run return run function rpg:lucifer_boss/p2/fruit/ripe_tick
scoreboard players remove #fruit_t rpg_lub 1
execute if score #fruit_t rpg_lub matches ..0 run function rpg:lucifer_boss/p2/fruit/ripen_next
