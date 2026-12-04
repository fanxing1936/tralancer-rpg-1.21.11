execute unless score #fight rpg_jq matches 1 run return run function rpg:bossgen/b/jacques/fight_end
scoreboard players set #hon rpg_bg 0
execute as @a if score @s rpg_bg_id = #h_jacques rpg_bg run scoreboard players set #hon rpg_bg 1
execute if score #hon rpg_bg matches 1 run return 0
execute at @e[type=minecraft:marker,tag=rpg.jqb.center,limit=1] unless entity @a[distance=..40,gamemode=!spectator,gamemode=!creative] run function rpg:jacques_boss/lose
