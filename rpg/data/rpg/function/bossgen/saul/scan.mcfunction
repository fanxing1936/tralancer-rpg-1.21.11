scoreboard players set #saul_scan rpg_bg 0
execute unless score #daytime rpg_bg matches 12000..18000 run return 0
execute if score #st_saul rpg_bg matches 1.. run return 0
execute if score #cd_saul rpg_bg > #now rpg_bg run return 0
execute as @a[scores={rpg_ob=100,rpg_sef=4..},gamemode=!spectator] at @s if dimension minecraft:overworld if biome ~ ~ ~ #rpg:bossgen/saul_biomes run function rpg:bossgen/saul/roll_player
