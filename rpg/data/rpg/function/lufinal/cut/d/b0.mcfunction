data modify entity @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] teleport_duration set value 0
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] run tp @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] ~0.000 ~4.000 ~40.000 -180.00 -33.02
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run function rpg:eschaton/summon
tag @e[type=minecraft:vindicator,tag=rpg.lec,tag=!rpg.luf.actor] add rpg.luf.cuttmp
tag @e[type=minecraft:vindicator,tag=rpg.lec] add rpg.luf.actor
tag @e[type=minecraft:vindicator,tag=rpg.lec,tag=rpg.luf.cuttmp] add rpg.luf.esc
execute as @e[tag=rpg.luf.phantom] run function rpg:lufinal/cut/kill_actor
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run summon minecraft:vindicator ~-36.03 ~ ~-25.25 {Tags:["rpg.pr.w.lucifer","rpg.luf.actor","rpg.luf.phantom","rpg.luf.cuttmp"],NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,attributes:[{id:"minecraft:scale",base:0.0625}],active_effects:[{id:"minecraft:invisibility",duration:-1,amplifier:0b,show_particles:0b}]}
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] run tp @e[tag=rpg.luf.phantom] ~-36.03 ~0.00 ~-25.25 -54.9751 0
execute as @e[tag=rpg.luf.tol,tag=!rpg.luf.daath] run data merge entity @s {start_interpolation:0,interpolation_duration:40,transformation:{scale:[0.01f,0.01f,0.01f]}}
execute as @a[tag=rpg.luf.cut] at @s run playsound minecraft:block.end_portal.spawn master @s ~ ~ ~ 1 0.5
