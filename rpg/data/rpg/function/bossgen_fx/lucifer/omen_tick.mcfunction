# 第 0 档：每秒一道地裂；第 2 档起每秒立起一根余烬柱（七柱色）；第 3 档七道烟影从四方冲进来
execute store result storage rpg:bossgen_fx m.yaw int 1 run random value 0..359
execute store result storage rpg:bossgen_fx m.d int 1 run random value 3..13
function rpg:bossgen_fx/lucifer/crack with storage rpg:bossgen_fx m
scoreboard players operation #i rpg_bg_life = #len rpg_bg_life
scoreboard players set #2 rpg_bg_life 2
scoreboard players operation #i rpg_bg_life /= #2 rpg_bg_life
scoreboard players operation #i rpg_bg_life -= #t rpg_bg_life
scoreboard players set #m1 rpg_bg_life -1
scoreboard players operation #i rpg_bg_life *= #m1 rpg_bg_life
scoreboard players operation #i rpg_bg_life /= #20 rpg_bg_life
execute if score #i rpg_bg_life matches 0 positioned ~0.0 ~ ~14.0 run function rpg:bossgen_fx/lucifer/pillar1
execute if score #i rpg_bg_life matches 1 positioned ~-10.95 ~ ~8.73 run function rpg:bossgen_fx/lucifer/pillar2
execute if score #i rpg_bg_life matches 2 positioned ~-13.65 ~ ~-3.12 run function rpg:bossgen_fx/lucifer/pillar3
execute if score #i rpg_bg_life matches 3 positioned ~-6.07 ~ ~-12.61 run function rpg:bossgen_fx/lucifer/pillar4
execute if score #i rpg_bg_life matches 4 positioned ~6.07 ~ ~-12.61 run function rpg:bossgen_fx/lucifer/pillar5
execute if score #i rpg_bg_life matches 5 positioned ~13.65 ~ ~-3.12 run function rpg:bossgen_fx/lucifer/pillar6
execute if score #i rpg_bg_life matches 6 positioned ~10.95 ~ ~8.73 run function rpg:bossgen_fx/lucifer/pillar7
execute if score #ph rpg_bg_life matches 3.. run particle minecraft:large_smoke ~16.00 ~1 ~0.00 -1.000 0 -0.000 0.9 0
execute if score #ph rpg_bg_life matches 3.. run particle minecraft:large_smoke ~9.98 ~1 ~12.51 -0.623 0 -0.782 0.9 0
execute if score #ph rpg_bg_life matches 3.. run particle minecraft:large_smoke ~-3.56 ~1 ~15.60 0.223 0 -0.975 0.9 0
execute if score #ph rpg_bg_life matches 3.. run particle minecraft:large_smoke ~-14.42 ~1 ~6.94 0.901 0 -0.434 0.9 0
execute if score #ph rpg_bg_life matches 3.. run particle minecraft:large_smoke ~-14.42 ~1 ~-6.94 0.901 0 0.434 0.9 0
execute if score #ph rpg_bg_life matches 3.. run particle minecraft:large_smoke ~-3.56 ~1 ~-15.60 0.223 0 0.975 0.9 0
execute if score #ph rpg_bg_life matches 3.. run particle minecraft:large_smoke ~9.98 ~1 ~-12.51 -0.623 0 0.782 0.9 0
execute if score #ph rpg_bg_life matches 3.. run playsound minecraft:entity.wither.ambient hostile @a[distance=..48] ~ ~ ~ 0.5 0.5
