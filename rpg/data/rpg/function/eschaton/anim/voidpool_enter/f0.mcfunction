# voidpool_enter 第 0 刻的姿势（每 2 刻一帧，补间 2 刻）。由 add_lufinal_models.py 烘焙。
execute at @s run playsound rpg:eschaton.pool_in hostile @a[distance=..24] ~ ~ ~ 2 1
execute on passengers if entity @s[type=minecraft:item_display] run function rpg:eschaton/anim/voidpool_enter/g0
