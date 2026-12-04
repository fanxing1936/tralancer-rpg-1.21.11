execute if score #tl_done rpg_bg matches 1 run return 0
scoreboard players set #tl_ok rpg_bg 0
execute if score @s rpg_taint matches 60.. run scoreboard players set #tl_ok rpg_bg 1
execute if items entity @s container.* minecraft:echo_shard[minecraft:custom_data~{rpg_sealed:1b}] run scoreboard players set #tl_ok rpg_bg 1
execute if items entity @s weapon.offhand minecraft:echo_shard[minecraft:custom_data~{rpg_sealed:1b}] run scoreboard players set #tl_ok rpg_bg 1
execute if score #tl_ok rpg_bg matches 0 run return 0
execute unless predicate {condition:"minecraft:random_chance",chance:0.1} run return 0
scoreboard players set #tl_done rpg_bg 1
scoreboard players operation #cd_tide_lord rpg_bg = #now rpg_bg
scoreboard players add #cd_tide_lord rpg_bg 72000
execute store result score #tl_p rpg_bg run random value 1..7
execute if biome ~ ~ ~ #rpg:bossgen/throne_1 run scoreboard players set #tl_p rpg_bg 1
execute if biome ~ ~ ~ #rpg:bossgen/throne_2 run scoreboard players set #tl_p rpg_bg 2
execute if biome ~ ~ ~ #rpg:bossgen/throne_3 run scoreboard players set #tl_p rpg_bg 3
execute if biome ~ ~ ~ #rpg:bossgen/throne_4 run scoreboard players set #tl_p rpg_bg 4
execute if biome ~ ~ ~ #rpg:bossgen/throne_5 run scoreboard players set #tl_p rpg_bg 5
execute if biome ~ ~ ~ #rpg:bossgen/throne_6 run scoreboard players set #tl_p rpg_bg 6
execute if biome ~ ~ ~ #rpg:bossgen/throne_7 run scoreboard players set #tl_p rpg_bg 7
execute if score #tl_p rpg_bg matches 1 run return run function rpg:bossgen/tide_lord/spawn_1
execute if score #tl_p rpg_bg matches 2 run return run function rpg:bossgen/tide_lord/spawn_2
execute if score #tl_p rpg_bg matches 3 run return run function rpg:bossgen/tide_lord/spawn_3
execute if score #tl_p rpg_bg matches 4 run return run function rpg:bossgen/tide_lord/spawn_4
execute if score #tl_p rpg_bg matches 5 run return run function rpg:bossgen/tide_lord/spawn_5
execute if score #tl_p rpg_bg matches 6 run return run function rpg:bossgen/tide_lord/spawn_6
execute if score #tl_p rpg_bg matches 7 run return run function rpg:bossgen/tide_lord/spawn_7
