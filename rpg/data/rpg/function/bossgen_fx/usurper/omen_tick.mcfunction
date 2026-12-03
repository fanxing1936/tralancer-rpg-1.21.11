# 每秒在半径 9 的圈上多亮一枚符文（72 柱法阵）
execute if score #s rpg_bg_life matches 1 positioned ~9.0 ~0.6 ~0.0 run function rpg:bossgen_fx/usurper/rune
execute if score #s rpg_bg_life matches 2 positioned ~8.46 ~0.6 ~3.08 run function rpg:bossgen_fx/usurper/rune
execute if score #s rpg_bg_life matches 3 positioned ~6.89 ~0.6 ~5.79 run function rpg:bossgen_fx/usurper/rune
execute if score #s rpg_bg_life matches 4 positioned ~4.5 ~0.6 ~7.79 run function rpg:bossgen_fx/usurper/rune
execute if score #s rpg_bg_life matches 5 positioned ~1.56 ~0.6 ~8.86 run function rpg:bossgen_fx/usurper/rune
execute if score #s rpg_bg_life matches 6 positioned ~-1.56 ~0.6 ~8.86 run function rpg:bossgen_fx/usurper/rune
execute if score #s rpg_bg_life matches 7 positioned ~-4.5 ~0.6 ~7.79 run function rpg:bossgen_fx/usurper/rune
execute if score #s rpg_bg_life matches 8 positioned ~-6.89 ~0.6 ~5.79 run function rpg:bossgen_fx/usurper/rune
execute if score #s rpg_bg_life matches 9 positioned ~-8.46 ~0.6 ~3.08 run function rpg:bossgen_fx/usurper/rune
execute if score #s rpg_bg_life matches 10 positioned ~-9.0 ~0.6 ~0.0 run function rpg:bossgen_fx/usurper/rune
execute if score #s rpg_bg_life matches 11 positioned ~-8.46 ~0.6 ~-3.08 run function rpg:bossgen_fx/usurper/rune
execute if score #s rpg_bg_life matches 12 positioned ~-6.89 ~0.6 ~-5.79 run function rpg:bossgen_fx/usurper/rune
execute if score #s rpg_bg_life matches 13 positioned ~-4.5 ~0.6 ~-7.79 run function rpg:bossgen_fx/usurper/rune
execute if score #s rpg_bg_life matches 14 positioned ~-1.56 ~0.6 ~-8.86 run function rpg:bossgen_fx/usurper/rune
execute if score #s rpg_bg_life matches 15 positioned ~1.56 ~0.6 ~-8.86 run function rpg:bossgen_fx/usurper/rune
execute if score #s rpg_bg_life matches 16 positioned ~4.5 ~0.6 ~-7.79 run function rpg:bossgen_fx/usurper/rune
execute if score #s rpg_bg_life matches 17 positioned ~6.89 ~0.6 ~-5.79 run function rpg:bossgen_fx/usurper/rune
execute if score #s rpg_bg_life matches 18 positioned ~8.46 ~0.6 ~-3.08 run function rpg:bossgen_fx/usurper/rune
execute if score #ph rpg_bg_life matches 2.. run particle minecraft:end_rod ~ ~0.5 ~ 8 0.1 8 0 10
