scoreboard players set #hunt_st rpg_bg 0
scoreboard players set #hunt_won rpg_bg 0
bossbar set rpg:bossgen_hunter visible false
bossbar set rpg:bossgen_hunter players
execute as @e[type=minecraft:vindicator,tag=rpg.bg.hunt,tag=rpg.tg] run function rpg:tower_guard/ai/remove
execute as @e[type=minecraft:vindicator,tag=rpg.bg.hunt,tag=rpg.rg] run function rpg:royal_guard/ai/remove
execute as @e[type=minecraft:vindicator,tag=rpg.bg.hunt,tag=rpg.ei] run function rpg:end_illager/ai/remove
kill @e[tag=rpg.bg.hunt]
execute at @e[type=minecraft:marker,tag=rpg.ev.mk,limit=1] run kill @e[tag=rpg.bg.fx,distance=..64]
