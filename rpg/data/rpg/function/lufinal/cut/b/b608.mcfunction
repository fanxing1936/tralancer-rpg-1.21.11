data modify entity @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] teleport_duration set value 0
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] run tp @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] ~-39.301 ~3.000 ~-27.544 -54.98 1.19
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run function rpg:lufinal/cut/fx/beam_burst
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run summon minecraft:vindicator ~-36.03 ~ ~-25.25 {Tags:["rpg.pr.w.lucifer","rpg.luf.actor","rpg.luf.phantom"],NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,attributes:[{id:"minecraft:scale",base:0.0625}],active_effects:[{id:"minecraft:invisibility",duration:-1,amplifier:0b,show_particles:0b}]}
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] run tp @e[tag=rpg.luf.phantom] ~-36.03 ~0.00 ~-25.25 -54.9751 0
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] positioned ~0.000 ~0.000 ~0.000 run function rpg:satan_heart/summon
tag @e[type=minecraft:vindicator,tag=rpg.lsh,tag=!rpg.luf.actor] add rpg.luf.cuttmp
tag @e[type=minecraft:vindicator,tag=rpg.lsh] add rpg.luf.actor
execute as @e[type=minecraft:vindicator,tag=rpg.lsh,tag=rpg.luf.cuttmp] run function rpg:satan_heart/anim/emerge
stopsound @a[tag=rpg.luf.cut] record rpg:bgm.lucifer1
stopsound @a[tag=rpg.luf.cut] record rpg:bgm.lucifer2
stopsound @a[tag=rpg.luf.cut] record rpg:bgm.lucifer3
stopsound @a[tag=rpg.luf.cut] record rpg:bgm.lucifer4
stopsound @a[tag=rpg.luf.cut] record rpg:bgm.prologue_waves
stopsound @a[tag=rpg.luf.cut] record rpg:bgm.prologue_intro
stopsound @a[tag=rpg.luf.cut] record rpg:bgm.prologue_michael
scoreboard players set #bgm_n rpg_lufinal 0
function rpg:lufinal/music/play {n:3}
title @a[tag=rpg.luf.cut] times 10 50 20
title @a[tag=rpg.luf.cut] subtitle {"text": "𝔗𝔥𝔢 𝔄𝔡𝔳𝔢𝔯𝔰𝔞𝔯𝔶", "color": "#8F7430"}
title @a[tag=rpg.luf.cut] title {"text": "撒旦", "color": "#DC4A3E", "bold": true}
