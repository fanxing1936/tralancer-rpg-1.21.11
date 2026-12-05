data modify entity @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] teleport_duration set value 0
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] run tp @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] ~-30.000 ~6.000 ~0.000 -90.00 9.46
function rpg:lufinal/music/stop
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~-10.000 ~0.000 ~0.000 run function rpg:satan_heart/summon
tag @e[type=minecraft:vindicator,tag=rpg.lsh,tag=!rpg.luf.actor] add rpg.luf.cuttmp
tag @e[type=minecraft:vindicator,tag=rpg.lsh] add rpg.luf.actor
tag @e[type=minecraft:vindicator,tag=rpg.lsh,tag=rpg.luf.cuttmp] add rpg.luf.sat
execute as @e[tag=rpg.luf.sat,type=minecraft:vindicator] run function rpg:satan_heart/anim/walk
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run function rpg:lufinal/fx/pool/radius {r:4}
