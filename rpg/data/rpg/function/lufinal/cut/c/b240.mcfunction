data modify entity @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] teleport_duration set value 0
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] run tp @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] ~0.000 ~1.000 ~18.000 -180.00 -6.34
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run function rpg:lufinal/cut/fx/beam_clear
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run function rpg:eschaton/summon
tag @e[type=minecraft:vindicator,tag=rpg.lec,tag=!rpg.luf.actor] add rpg.luf.cuttmp
tag @e[type=minecraft:vindicator,tag=rpg.lec] add rpg.luf.actor
execute as @e[type=minecraft:vindicator,tag=rpg.lec,tag=rpg.luf.cuttmp] run function rpg:eschaton/anim/spawn
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run function rpg:lufinal/fx/pool/rise
