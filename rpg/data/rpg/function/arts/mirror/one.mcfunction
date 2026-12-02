execute store result storage rpg:arts tmp.id int 1 run scoreboard players get @s rpg_fg_id
execute store result storage rpg:arts tmp.sid int 1 run scoreboard players get @s rpg_art_sid
execute store result storage rpg:arts tmp.c int 1 run scoreboard players get @s rpg_art_cls
summon minecraft:item_display ~ ~ ~ {Tags:["rpg.art.tmp"],view_range:0f}
execute unless entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] run return 0
function rpg:arts/mirror/one_m with storage rpg:arts tmp
kill @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1]
function rpg:arts/glint/refresh
