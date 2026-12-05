execute unless score #cut rpg_lufinal matches 0 run return 0
execute unless score #fight rpg_lub matches 1 run return run function rpg:bossgen/b/lucifer/fight_end
scoreboard players set #hon rpg_bg 0
execute as @a if score @s rpg_bg_id = #h_lucifer rpg_bg run scoreboard players set #hon rpg_bg 1
execute if score #hon rpg_bg matches 1 run return 0
execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] unless entity @a[distance=..62,gamemode=!spectator,gamemode=!creative] run function rpg:lucifer_boss/lose
