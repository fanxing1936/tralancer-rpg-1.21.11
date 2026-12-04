execute if score #st_michael rpg_bg matches 1.. run return 0
execute if score #fight rpg_mk matches 1 run return 0
execute if score #cd_michael rpg_bg > #now rpg_bg run return 0
scoreboard players set #ms_picked rpg_bg 0
execute as @a[distance=..48,scores={rpg_ob=100,rpg_sef=8..},gamemode=!spectator] at @s run function rpg:bossgen/michael/from_star_one
