data modify entity @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] teleport_duration set value 0
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] run tp @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] ~0.000 ~2.000 ~10.000 -180.00 -66.80
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run summon minecraft:vindicator ~ ~28 ~-1 {Tags:["rpg.michael_spirit.carrier","rpg.luf.actor","rpg.luf.mic","rpg.luf.cuttmp"],NoAI:1b,NoGravity:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,active_effects:[{id:"minecraft:invisibility",duration:-1,amplifier:0b,show_particles:0b}]}
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] run tp @e[tag=rpg.luf.mic] ~0.00 ~28.00 ~-1.00 0 0
