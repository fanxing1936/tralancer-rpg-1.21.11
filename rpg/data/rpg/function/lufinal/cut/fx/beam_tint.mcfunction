$execute as @e[tag=rpg.luf.cb$(i)] run data modify entity @s item.components."minecraft:custom_model_data".colors set value [I;$(c)]
$execute at @e[tag=rpg.luf.cb$(i),limit=1] run particle minecraft:dust{color:[0.72,0.2,0.16],scale:2.5} ~ ~ ~ 3 4 3 0 30 force @a[distance=..240]
