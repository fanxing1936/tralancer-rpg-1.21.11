execute if score #cd_tide_lord rpg_bg > #now rpg_bg run return 0
scoreboard players set #tl_done rpg_bg 0
execute as @a[scores={rpg_ob=100},gamemode=!spectator] at @s if dimension minecraft:overworld run function rpg:bossgen/tide_lord/check_one
