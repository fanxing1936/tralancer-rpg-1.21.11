# emerge 第 38 刻的姿势（每 1 刻一帧，补间 1 刻）。由 add_lufinal_models.py 烘焙。
data modify storage rpg:satan_heart pose set value {}
execute on passengers if entity @s[type=minecraft:item_display,tag=rpg.lsh.part] run function rpg:satan_heart/anim/apply with entity @s item.components."minecraft:custom_data"
