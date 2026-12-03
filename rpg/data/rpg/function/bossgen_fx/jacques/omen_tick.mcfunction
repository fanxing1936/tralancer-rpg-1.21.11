# 第 1–7 秒每秒立起一根火刑柱；之后每秒柱顶添火
execute if score #s rpg_bg_life matches 1 positioned ~0.0 ~ ~10.0 run function rpg:bossgen_fx/jacques/stake
execute if score #s rpg_bg_life matches 2 positioned ~-7.82 ~ ~6.23 run function rpg:bossgen_fx/jacques/stake
execute if score #s rpg_bg_life matches 3 positioned ~-9.75 ~ ~-2.23 run function rpg:bossgen_fx/jacques/stake
execute if score #s rpg_bg_life matches 4 positioned ~-4.34 ~ ~-9.01 run function rpg:bossgen_fx/jacques/stake
execute if score #s rpg_bg_life matches 5 positioned ~4.34 ~ ~-9.01 run function rpg:bossgen_fx/jacques/stake
execute if score #s rpg_bg_life matches 6 positioned ~9.75 ~ ~-2.23 run function rpg:bossgen_fx/jacques/stake
execute if score #s rpg_bg_life matches 7 positioned ~7.82 ~ ~6.23 run function rpg:bossgen_fx/jacques/stake
execute if score #s rpg_bg_life matches 8.. run particle minecraft:flame ~ ~3 ~ 9 0.4 9 0.01 24
execute if score #s rpg_bg_life matches 8.. run playsound minecraft:block.fire.ambient hostile @a[distance=..24] ~ ~ ~ 0.8 0.8
