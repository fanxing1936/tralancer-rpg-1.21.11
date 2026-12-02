# 锻造符石的 F（rpg:forge/stone/swap 换回来之后调用）：先不放，等 0.3 秒看是不是双击
execute store result score #now rpg_art run time query gametime
execute if score @s rpg_art_fw >= #now rpg_art run return run function rpg:arts/fdouble
scoreboard players operation @s rpg_art_fw = #now rpg_art
scoreboard players add @s rpg_art_fw 6
scoreboard players operation @s rpg_art_sp = #now rpg_art
scoreboard players add @s rpg_art_sp 7
