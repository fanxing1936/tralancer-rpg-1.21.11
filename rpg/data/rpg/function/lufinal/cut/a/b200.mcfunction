execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] run tp @e[tag=rpg.luf.luc1] ~0.00 ~0.00 ~0.00 0 0
execute as @e[tag=rpg.luf.luc1,type=minecraft:vindicator] run function rpg:lucifer_lord/anim/enter/spear_plant
