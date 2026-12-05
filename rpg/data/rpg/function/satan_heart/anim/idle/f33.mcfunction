# idle 第 33 刻的姿势（每 1 刻一帧，补间 1 刻）。由 add_lufinal_models.py 烘焙。
data modify storage rpg:satan_heart pose set value {"j_spine_14":{translation:[0.15802f,1.41385f,-14.30817f],left_rotation:[0.66264f,0.01065f,-0.01345f,0.74874f],scale:[12.95085f,12.95085f,12.95085f],right_rotation:[0f,0f,0f,1f]}}
execute on passengers if entity @s[type=minecraft:item_display,tag=rpg.lsh.part] run function rpg:satan_heart/anim/apply with entity @s item.components."minecraft:custom_data"
