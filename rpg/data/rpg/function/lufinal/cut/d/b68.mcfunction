data modify entity @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] teleport_duration set value 0
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] run tp @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] ~0.000 ~2.019 ~9.994 -180.00 -66.81
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run summon minecraft:vindicator ~ ~29.875 ~-1 {Tags:["rpg.michael_spirit.carrier","rpg.luf.actor","rpg.luf.mic","rpg.luf.cuttmp"],NoAI:1b,NoGravity:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,attributes:[{id:"minecraft:scale",base:0.0625}],active_effects:[{id:"minecraft:invisibility",duration:-1,amplifier:0b,show_particles:0b}]}
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] run tp @e[tag=rpg.luf.mic] ~0.00 ~29.88 ~-1.00 0 0
stopsound @a[tag=rpg.luf.cut] record rpg:bgm.lucifer1
stopsound @a[tag=rpg.luf.cut] record rpg:bgm.lucifer2
stopsound @a[tag=rpg.luf.cut] record rpg:bgm.lucifer3
stopsound @a[tag=rpg.luf.cut] record rpg:bgm.lucifer4
stopsound @a[tag=rpg.luf.cut] record rpg:bgm.prologue_waves
stopsound @a[tag=rpg.luf.cut] record rpg:bgm.prologue_intro
stopsound @a[tag=rpg.luf.cut] record rpg:bgm.prologue_michael
scoreboard players set #bgm_n rpg_lufinal 0
execute as @a[tag=rpg.luf.cut] at @s run playsound rpg:bgm.prologue_michael record @s ~ ~ ~ 1 1
