# 一阶段借权：第 6 柱 贝利尔 · 迷乱（0.8 倍伤害，不记罪证，不碰驱魔进度）
scoreboard players set #borrow_pct rpg_lub 80
scoreboard players set @s rpg_dm_lord 6
tag @s add rpg.dm.cast
function rpg:taint/sk6_2
tag @s remove rpg.dm.cast
scoreboard players set @s rpg_dm_lord 1
scoreboard players set #borrow_pct rpg_lub 0
tag @e[type=minecraft:vex,tag=rpg.demon.fly,distance=..8] add rpg.lub.fly
