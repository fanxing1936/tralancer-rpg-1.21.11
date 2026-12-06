scoreboard players set #on rpg_bg_life 1
# 用户提供的大教堂里，雕像打 rpg.bg.statue 标签（展示实体或盔甲架）：一齐转头看向宿主
execute as @e[tag=rpg.bg.statue,distance=..48] at @s facing entity @p[distance=..48] feet run tp @s ~ ~ ~ ~ 0
scoreboard players set @s rpg_hud_hold 40
title @s actionbar ["",{"text":"所有的雕像都在看你。","color":"#9C9A94","bold":false,"italic":true}]
playsound minecraft:block.stone.place hostile @a[distance=..48] ~ ~ ~ 1 0.5
summon minecraft:item_display ~ ~0.05 ~ {Tags:["rpg.bg.fx","rpg.bg.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:usurper_fx/hexagram","minecraft:custom_model_data":{colors:[6478312]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[16f,1f,16f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_life 2400
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_kd 2
tag @e[tag=rpg.bg.fxnew] remove rpg.bg.fxnew
summon minecraft:item_display ~ ~0.06 ~ {Tags:["rpg.bg.fx","rpg.bg.fxnew"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"rpg:usurper_fx/ring","minecraft:custom_model_data":{colors:[15267071]}}},brightness:{sky:15,block:15},teleport_duration:1,interpolation_duration:3,view_range:2f,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[20f,1f,20f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_life 2400
scoreboard players set @e[tag=rpg.bg.fxnew] rpg_bg_kd 1
tag @e[tag=rpg.bg.fxnew] remove rpg.bg.fxnew
