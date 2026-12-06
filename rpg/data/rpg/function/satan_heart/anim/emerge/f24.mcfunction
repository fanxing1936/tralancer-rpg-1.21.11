# emerge 第 24 刻的姿势（每 2 刻一帧，补间 2 刻）。由 add_lufinal_models.py 烘焙。
execute at @s run playsound rpg:satan_heart.step hostile @a[distance=..24] ~ ~ ~ 1.4 0.7
execute on passengers if entity @s[type=minecraft:item_display] run function rpg:satan_heart/anim/emerge/g24
