scoreboard players set @s rpg_lub_st 0
scoreboard players set @s rpg_lub_sk 0
scoreboard players set @s rpg_lub_t 0
data merge entity @s {NoAI:0b,Invulnerable:0b}
execute if score #enraged rpg_lub matches 0 run scoreboard players set @s rpg_lub_cd 60
# 狂暴：间隔缩短 30%（60 -> 42 刻）
execute if score #enraged rpg_lub matches 1 run scoreboard players set @s rpg_lub_cd 42
execute as @e[tag=rpg.lub.rig,limit=1] at @s run function rpg:eschaton/anim/walk
