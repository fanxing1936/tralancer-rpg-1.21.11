scoreboard players set @s rpg_lub_st 1
scoreboard players set @s rpg_lub_sk 41
scoreboard players set @s rpg_lub_t 0
data merge entity @s {NoAI:1b}
execute facing entity @e[tag=rpg.unit.f,distance=..58,limit=1,sort=nearest] feet run tp @s ~ ~ ~ ~ 0
execute store result storage rpg:lub_m m.yaw int 1 run data get entity @s Rotation[0] 1
function rpg:lufinal/fx/charge/warn with storage rpg:lub_m m
execute as @e[tag=rpg.lub.rig,limit=1] at @s run function rpg:eschaton/anim/charge
