$data modify storage rpg:arts r set from storage rpg:arts p$(id).inv
function rpg:arts/rest/loop
item replace entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents with minecraft:air
$execute if data storage rpg:arts p$(id).main run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item set from storage rpg:arts p$(id).main
$execute if data storage rpg:arts p$(id).main run item replace entity @s container.$(home) from entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents
item replace entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents with minecraft:air
$execute if data storage rpg:arts p$(id).off run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item set from storage rpg:arts p$(id).off
$execute if data storage rpg:arts p$(id).off run item replace entity @s weapon.offhand from entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents
item replace entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents with minecraft:air
$execute if data storage rpg:arts p$(id).offx run data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item set from storage rpg:arts p$(id).offx
$execute if data storage rpg:arts p$(id).offx run item replace entity @s weapon.offhand from entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents
$data remove storage rpg:arts p$(id)
