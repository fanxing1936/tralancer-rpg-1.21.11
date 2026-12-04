execute unless entity @e[type=minecraft:vindicator,tag=rpg.bg.hunter] run return run function rpg:bossgen/hunt/win_fallback
execute store result score #hhp rpg_bg run data get entity @e[type=minecraft:vindicator,tag=rpg.bg.hunter,limit=1] Health 1
execute store result bossbar rpg:bossgen_hunter value run scoreboard players get #hhp rpg_bg
execute at @e[type=minecraft:vindicator,tag=rpg.bg.hunter,limit=1] run bossbar set rpg:bossgen_hunter players @a[distance=..48]
scoreboard players set #hnear rpg_bg 0
execute at @e[type=minecraft:vindicator,tag=rpg.bg.hunter,limit=1] as @a[distance=..96,gamemode=!spectator] if score @s rpg_bg_id = #h_hunt rpg_bg run scoreboard players set #hnear rpg_bg 1
execute if score #hnear rpg_bg matches 0 run return run function rpg:bossgen/hunt/escape
scoreboard players remove #hunt_tm rpg_bg 1
execute if score #hunt_tm rpg_bg matches ..0 run return run function rpg:bossgen/hunt/escape
