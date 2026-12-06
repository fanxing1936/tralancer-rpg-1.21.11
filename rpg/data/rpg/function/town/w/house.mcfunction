# 一栋房子（as 房子 marker at 模板原点）：按朝向挑函数
execute store result score #hy rpg_tw run data get entity @s Rotation[0]
scoreboard players set #hr rpg_tw 0
execute if score #hy rpg_tw matches 80..100 run scoreboard players set #hr rpg_tw 1
execute if score #hy rpg_tw matches 170..190 run scoreboard players set #hr rpg_tw 2
execute if score #hy rpg_tw matches -190..-170 run scoreboard players set #hr rpg_tw 2
execute if score #hy rpg_tw matches 260..280 run scoreboard players set #hr rpg_tw 3
execute if score #hy rpg_tw matches -100..-80 run scoreboard players set #hr rpg_tw 3
execute if data entity @s {data:{k:"angel_statue"}} run function rpg:town/w/f/angel_statue
execute if data entity @s {data:{k:"barn"}} run function rpg:town/w/f/barn
execute if data entity @s {data:{k:"castle_nicolae"}} run function rpg:town/w/f/castle_nicolae
execute if data entity @s {data:{k:"church_glimmerhall"}} run function rpg:town/w/f/church_glimmerhall
execute if data entity @s {data:{k:"church_gothic"}} run function rpg:town/w/f/church_gothic
execute if data entity @s {data:{k:"church_white"}} run function rpg:town/w/f/church_white
execute if data entity @s {data:{k:"cottage_1000"}} run function rpg:town/w/f/cottage_1000
execute if data entity @s {data:{k:"cozy_manor"}} run function rpg:town/w/f/cozy_manor
execute if data entity @s {data:{k:"fisherman_house"}} run function rpg:town/w/f/fisherman_house
execute if data entity @s {data:{k:"folk_house"}} run function rpg:town/w/f/folk_house
execute if data entity @s {data:{k:"green_house_big"}} run function rpg:town/w/f/green_house_big
execute if data entity @s {data:{k:"green_house_medium"}} run function rpg:town/w/f/green_house_medium
execute if data entity @s {data:{k:"green_house_small"}} run function rpg:town/w/f/green_house_small
execute if data entity @s {data:{k:"half_timbered"}} run function rpg:town/w/f/half_timbered
execute if data entity @s {data:{k:"lake_mansion"}} run function rpg:town/w/f/lake_mansion
execute if data entity @s {data:{k:"lone_fort"}} run function rpg:town/w/f/lone_fort
execute if data entity @s {data:{k:"meadow_house"}} run function rpg:town/w/f/meadow_house
execute if data entity @s {data:{k:"medieval_street"}} run function rpg:town/w/f/medieval_street
execute if data entity @s {data:{k:"old_fiefdom"}} run function rpg:town/w/f/old_fiefdom
execute if data entity @s {data:{k:"orc_camp"}} run function rpg:town/w/f/orc_camp
execute if data entity @s {data:{k:"roadside_tavern"}} run function rpg:town/w/f/roadside_tavern
execute if data entity @s {data:{k:"rustic_house"}} run function rpg:town/w/f/rustic_house
execute if data entity @s {data:{k:"serene_manor"}} run function rpg:town/w/f/serene_manor
execute if data entity @s {data:{k:"survival_1"}} run function rpg:town/w/f/survival_1
execute if data entity @s {data:{k:"survival_10"}} run function rpg:town/w/f/survival_10
execute if data entity @s {data:{k:"survival_2"}} run function rpg:town/w/f/survival_2
execute if data entity @s {data:{k:"survival_3"}} run function rpg:town/w/f/survival_3
execute if data entity @s {data:{k:"survival_4"}} run function rpg:town/w/f/survival_4
execute if data entity @s {data:{k:"survival_5"}} run function rpg:town/w/f/survival_5
execute if data entity @s {data:{k:"survival_6"}} run function rpg:town/w/f/survival_6
execute if data entity @s {data:{k:"survival_8"}} run function rpg:town/w/f/survival_8
execute if data entity @s {data:{k:"survival_9"}} run function rpg:town/w/f/survival_9
execute if data entity @s {data:{k:"tutorial_house"}} run function rpg:town/w/f/tutorial_house
