# 星按强度档长大；第 2 档起光柱落地，第 3 档羽毛飘下
execute if score #ph rpg_bg_life matches 0 as @e[tag=rpg.bg.star,distance=..48] run data merge entity @s {start_interpolation:0,interpolation_duration:20,transformation:{scale:[15f,15f,15f]}}
execute if score #ph rpg_bg_life matches 1 as @e[tag=rpg.bg.star,distance=..48] run data merge entity @s {start_interpolation:0,interpolation_duration:20,transformation:{scale:[30f,30f,30f]}}
execute if score #ph rpg_bg_life matches 2 as @e[tag=rpg.bg.star,distance=..48] run data merge entity @s {start_interpolation:0,interpolation_duration:20,transformation:{scale:[50f,50f,50f]}}
execute if score #ph rpg_bg_life matches 3 as @e[tag=rpg.bg.star,distance=..48] run data merge entity @s {start_interpolation:0,interpolation_duration:20,transformation:{scale:[75f,75f,75f]}}
execute if score #ph rpg_bg_life matches 2.. run particle minecraft:end_rod ~ ~18 ~ 0.4 14 0.4 0 20
execute if score #ph rpg_bg_life matches 3.. run particle minecraft:white_ash ~ ~8 ~ 8 4 8 0 40
execute if score #ph rpg_bg_life matches 3.. run playsound minecraft:block.beacon.ambient hostile @a[distance=..48] ~ ~ ~ 0.6 1.8
