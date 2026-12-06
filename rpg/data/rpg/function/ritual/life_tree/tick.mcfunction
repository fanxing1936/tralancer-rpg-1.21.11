scoreboard players add #life_tree rpg_lt_tick 1
execute if score #life_tree rpg_lt_tick matches 10.. run scoreboard players set #life_tree rpg_lt_tick 0
execute if score #life_tree rpg_lt_tick matches 0 run execute as @e[type=minecraft:marker,tag=rpg.ritual.life_tree] at @s run function rpg:ritual/life_tree/draw
# 老存档里的粒子树阵心：第一次扫到时补铺贴图（2026-12-06 改成贴图版）
execute if score #life_tree rpg_lt_tick matches 0 run execute as @e[type=minecraft:marker,tag=rpg.ritual.life_tree,tag=!rpg.lt.v2] at @s run function rpg:ritual/life_tree/upgrade
