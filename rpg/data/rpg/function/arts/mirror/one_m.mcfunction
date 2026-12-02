$execute if score #k rpg_art matches 1 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item set from storage rpg:arts p$(id).main
$execute if score #k rpg_art matches 1 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_data".rpg_art set value {sid:$(sid),k:1}
$execute if score #k rpg_art matches 1 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_name" set from storage rpg:arts names.c$(c)k1
execute if score #k rpg_art matches 1 run item replace entity @s hotbar.0 from entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents
$execute if score #k rpg_art matches 2 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item set from storage rpg:arts p$(id).main
$execute if score #k rpg_art matches 2 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_data".rpg_art set value {sid:$(sid),k:2}
$execute if score #k rpg_art matches 2 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_name" set from storage rpg:arts names.c$(c)k2
execute if score #k rpg_art matches 2 run item replace entity @s hotbar.1 from entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents
$execute if score #k rpg_art matches 3 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item set from storage rpg:arts p$(id).main
$execute if score #k rpg_art matches 3 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_data".rpg_art set value {sid:$(sid),k:3}
$execute if score #k rpg_art matches 3 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_name" set from storage rpg:arts names.c$(c)k3
execute if score #k rpg_art matches 3 run item replace entity @s hotbar.2 from entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents
$execute if score #k rpg_art matches 4 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item set from storage rpg:arts p$(id).main
$execute if score #k rpg_art matches 4 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_data".rpg_art set value {sid:$(sid),k:4}
$execute if score #k rpg_art matches 4 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_name" set from storage rpg:arts names.c$(c)k4
execute if score #k rpg_art matches 4 run item replace entity @s hotbar.3 from entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents
$execute if score #k rpg_art matches 5 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item set from storage rpg:arts p$(id).main
$execute if score #k rpg_art matches 5 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_data".rpg_art set value {sid:$(sid),k:5}
$execute if score #k rpg_art matches 5 run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_name" set from storage rpg:arts names.c$(c)k5
execute if score #k rpg_art matches 5 run item replace entity @s hotbar.4 from entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents
