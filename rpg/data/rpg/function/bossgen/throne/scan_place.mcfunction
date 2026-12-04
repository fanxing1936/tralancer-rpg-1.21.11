scoreboard players set #th_scan rpg_bg 0
execute if score #bq_st rpg_bg matches 1.. run return 0
execute if score #th_s1 rpg_bg matches 0 as @a[scores={rpg_ob=100},gamemode=!spectator] at @s if dimension minecraft:overworld if biome ~ ~ ~ #rpg:bossgen/throne_1 run function rpg:bossgen/throne/try_place_1
execute if score #th_s2 rpg_bg matches 0 as @a[scores={rpg_ob=100},gamemode=!spectator] at @s if dimension minecraft:overworld if biome ~ ~ ~ #rpg:bossgen/throne_2 run function rpg:bossgen/throne/try_place_2
execute if score #th_s3 rpg_bg matches 0 as @a[scores={rpg_ob=100},gamemode=!spectator] at @s if dimension minecraft:overworld if biome ~ ~ ~ #rpg:bossgen/throne_3 run function rpg:bossgen/throne/try_place_3
execute if score #th_s4 rpg_bg matches 0 as @a[scores={rpg_ob=100},gamemode=!spectator] at @s if dimension minecraft:overworld if biome ~ ~ ~ #rpg:bossgen/throne_4 run function rpg:bossgen/throne/try_place_4
execute if score #th_s5 rpg_bg matches 0 as @a[scores={rpg_ob=100},gamemode=!spectator] at @s if dimension minecraft:overworld if biome ~ ~ ~ #rpg:bossgen/throne_5 run function rpg:bossgen/throne/try_place_5
execute if score #th_s6 rpg_bg matches 0 as @a[scores={rpg_ob=100},gamemode=!spectator] at @s if dimension minecraft:overworld if biome ~ ~ ~ #rpg:bossgen/throne_6 run function rpg:bossgen/throne/try_place_6
execute if score #th_s7 rpg_bg matches 0 as @a[scores={rpg_ob=100},gamemode=!spectator] at @s if dimension minecraft:overworld if biome ~ ~ ~ #rpg:bossgen/throne_7 run function rpg:bossgen/throne/try_place_7
