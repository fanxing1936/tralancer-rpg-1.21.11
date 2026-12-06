# attack 第 6 刻的姿势（每 3 刻一帧，补间 3 刻）。由 add_lufinal_models.py 烘焙。
execute at @s run playsound rpg:leaper.attack hostile @a[distance=..24] ~ ~ ~ 1 1
execute on passengers if entity @s[type=minecraft:item_display] run function rpg:leaper/anim/attack/g6
