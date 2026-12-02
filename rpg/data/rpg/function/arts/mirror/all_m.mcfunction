$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item set from storage rpg:arts p$(id).main
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_data".rpg_art set value {sid:$(sid),k:1}
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_name" set from storage rpg:arts names.c$(c)k1
item replace entity @s hotbar.0 from entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item set from storage rpg:arts p$(id).main
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_data".rpg_art set value {sid:$(sid),k:2}
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_name" set from storage rpg:arts names.c$(c)k2
item replace entity @s hotbar.1 from entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item set from storage rpg:arts p$(id).main
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_data".rpg_art set value {sid:$(sid),k:3}
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_name" set from storage rpg:arts names.c$(c)k3
item replace entity @s hotbar.2 from entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item set from storage rpg:arts p$(id).main
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_data".rpg_art set value {sid:$(sid),k:4}
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_name" set from storage rpg:arts names.c$(c)k4
item replace entity @s hotbar.3 from entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item set from storage rpg:arts p$(id).main
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_data".rpg_art set value {sid:$(sid),k:5}
$data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_name" set from storage rpg:arts names.c$(c)k5
item replace entity @s hotbar.4 from entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents
execute if items entity @s hotbar.5 *[minecraft:custom_data~{rpg_art:{}}] run item replace entity @s hotbar.5 with minecraft:air
execute if items entity @s hotbar.6 *[minecraft:custom_data~{rpg_art:{}}] run item replace entity @s hotbar.6 with minecraft:air
execute if items entity @s hotbar.7 *[minecraft:custom_data~{rpg_art:{}}] run item replace entity @s hotbar.7 with minecraft:air
execute if items entity @s hotbar.8 *[minecraft:custom_data~{rpg_art:{}}] run item replace entity @s hotbar.8 with minecraft:air
$execute if score @s rpg_art_cl2 matches 1.. run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item set from storage rpg:arts p$(id).off
$execute if score @s rpg_art_cl2 matches 1.. run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item.components."minecraft:custom_data".rpg_art set value {sid:$(sid),k:0,o:1b}
execute if score @s rpg_art_cl2 matches 1.. run item replace entity @s weapon.offhand from entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents
execute unless score @s rpg_art_cl2 matches 1.. run item replace entity @s weapon.offhand with minecraft:air
