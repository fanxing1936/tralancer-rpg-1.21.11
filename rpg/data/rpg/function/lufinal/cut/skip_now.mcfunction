tag @a remove rpg.luf.voted
function rpg:lufinal/sub/clear
execute if score #cut rpg_lufinal matches 2 at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] run function rpg:lufinal/cut/skip_b
execute if score #cut rpg_lufinal matches 3 at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] run function rpg:lufinal/cut/skip_c
execute if score #cut rpg_lufinal matches 4 at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] run function rpg:lufinal/pillars/shatter
function rpg:lufinal/cut/finish
