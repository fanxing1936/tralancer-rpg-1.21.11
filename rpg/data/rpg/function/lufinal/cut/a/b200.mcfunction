execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~11.375 ~-18.000 run function rpg:lucifer_lord/debug/summon
tag @e[tag=rpg.lu.candidate,tag=!rpg.luf.actor] add rpg.luf.cuttmp
tag @e[tag=rpg.lu.candidate,tag=!rpg.luf.actor] add rpg.luf.luc1
tag @e[tag=rpg.luf.luc1] add rpg.luf.actor
execute as @e[tag=rpg.luf.luc1,type=minecraft:vindicator] run data merge entity @s {NoGravity:1b}
execute as @e[tag=rpg.luf.luc1,type=minecraft:vindicator] run attribute @s minecraft:scale base set 0.0625
execute as @e[tag=rpg.luf.luc1,type=minecraft:vindicator] run function rpg:lucifer_lord/anim/enter/descend
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run particle minecraft:dust{color:[0.37,0.84,0.55],scale:1.6} ~ ~10 ~-18 0.5 2 0.5 0 60 force @a[tag=rpg.luf.cut]
