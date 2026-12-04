execute if score #outpost_built rpg_bg matches 1.. run return 0
execute if score #bq_st rpg_bg matches 1.. run return 0
execute as @a[scores={rpg_ob=100},gamemode=!spectator] at @s if dimension minecraft:overworld if biome ~ ~ ~ #rpg:bossgen/outpost_biomes run function rpg:bossgen/jacques/outpost_try_place
