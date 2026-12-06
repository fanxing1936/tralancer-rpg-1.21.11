data modify entity @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] teleport_duration set value 0
execute at @e[type=minecraft:marker,tag=rpg.luf.anchor,limit=1] run tp @e[type=minecraft:item_display,tag=rpg.luf.cam,limit=1] ~17.083 ~8.000 ~18.044 136.70 11.31
stopsound @a[tag=rpg.luf.cut] record rpg:bgm.lucifer1
stopsound @a[tag=rpg.luf.cut] record rpg:bgm.lucifer2
stopsound @a[tag=rpg.luf.cut] record rpg:bgm.lucifer3
stopsound @a[tag=rpg.luf.cut] record rpg:bgm.lucifer4
stopsound @a[tag=rpg.luf.cut] record rpg:bgm.prologue_waves
stopsound @a[tag=rpg.luf.cut] record rpg:bgm.prologue_intro
stopsound @a[tag=rpg.luf.cut] record rpg:bgm.prologue_michael
scoreboard players set #bgm_n rpg_lufinal 0
execute as @e[tag=rpg.luf.esc,type=minecraft:vindicator] run function rpg:eschaton/anim/death
execute as @a[tag=rpg.luf.cut] at @s run playsound minecraft:entity.wither.death master @s ~ ~ ~ 1 0.5
