# 叫停：64 格内本系统的画面 6 刻内淡出
execute as @e[tag=rpg.bg.fx,distance=..64] run scoreboard players set @s rpg_bg_life 6
execute as @e[tag=rpg.bg.fx,distance=..64] run scoreboard players set @s rpg_bg_kd 25
particle minecraft:large_smoke ~ ~1 ~ 1.5 0.6 1.5 0.02 24
playsound minecraft:block.fire.extinguish hostile @a[distance=..24] ~ ~ ~ 0.6 0.6
