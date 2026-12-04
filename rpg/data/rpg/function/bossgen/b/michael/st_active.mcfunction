execute if score #pro rpg_mk matches 1 run return 0
execute unless score #fight rpg_mk matches 1 run return run function rpg:bossgen/b/michael/fight_end
scoreboard players set #hon rpg_bg 0
execute as @a if score @s rpg_bg_id = #h_michael rpg_bg run scoreboard players set #hon rpg_bg 1
execute if score #hon rpg_bg matches 1 run return 0
execute at @e[type=minecraft:marker,tag=rpg.mkb.center,limit=1,predicate=!rpg:in_prologue] unless entity @a[distance=..40,gamemode=!spectator,gamemode=!creative] run function rpg:michael_boss/lose
