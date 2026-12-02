execute unless data storage rpg:arts r[0] run return 0
execute store result storage rpg:arts rs.s int 1 run data get storage rpg:arts r[0].Slot
data remove storage rpg:arts r[0].Slot
item replace entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] contents with minecraft:air
data modify entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] item set from storage rpg:arts r[0]
function rpg:arts/rest/put with storage rpg:arts rs
data remove storage rpg:arts r[0]
function rpg:arts/rest/loop
