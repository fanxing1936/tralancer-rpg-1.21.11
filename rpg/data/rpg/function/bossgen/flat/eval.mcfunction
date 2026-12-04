scoreboard players set #fok rpg_bg 1
scoreboard players set #fmn rpg_bg 9999
scoreboard players set #fmx rpg_bg -9999
execute unless loaded ~ ~ ~ run return run scoreboard players set #fok rpg_bg 0
execute if score #chk_lair rpg_bg matches 0 if entity @e[type=minecraft:marker,tag=rpg.tw.c,scores={rpg_tw_id=1..20},distance=..112] run return run scoreboard players set #fok rpg_bg 0
execute if entity @e[type=minecraft:marker,tag=rpg.slb.center,distance=..64] run return run scoreboard players set #fok rpg_bg 0
execute if entity @e[type=minecraft:marker,tag=rpg.jqb.center,distance=..64] run return run scoreboard players set #fok rpg_bg 0
execute if entity @e[type=minecraft:marker,tag=rpg.pf.center,distance=..64] run return run scoreboard players set #fok rpg_bg 0
execute if entity @e[type=minecraft:marker,tag=rpg.usb.center,distance=..64] run return run scoreboard players set #fok rpg_bg 0
execute if entity @e[type=minecraft:marker,tag=rpg.mkb.center,distance=..64] run return run scoreboard players set #fok rpg_bg 0
execute if entity @e[type=minecraft:marker,tag=rpg.lub.center,distance=..64] run return run scoreboard players set #fok rpg_bg 0
execute if score #fok rpg_bg matches 1 positioned ~-28 ~ ~-28 run function rpg:bossgen/flat/sample_pt
execute if score #fok rpg_bg matches 1 positioned ~-28 ~ ~0 run function rpg:bossgen/flat/sample_pt
execute if score #fok rpg_bg matches 1 positioned ~-28 ~ ~28 run function rpg:bossgen/flat/sample_pt
execute if score #fok rpg_bg matches 1 positioned ~0 ~ ~-28 run function rpg:bossgen/flat/sample_pt
execute if score #fok rpg_bg matches 1 positioned ~0 ~ ~0 run function rpg:bossgen/flat/sample_pt
execute if score #fok rpg_bg matches 1 positioned ~0 ~ ~28 run function rpg:bossgen/flat/sample_pt
execute if score #fok rpg_bg matches 1 positioned ~28 ~ ~-28 run function rpg:bossgen/flat/sample_pt
execute if score #fok rpg_bg matches 1 positioned ~28 ~ ~0 run function rpg:bossgen/flat/sample_pt
execute if score #fok rpg_bg matches 1 positioned ~28 ~ ~28 run function rpg:bossgen/flat/sample_pt
execute if score #fok rpg_bg matches 0 run return 0
scoreboard players operation #fsp rpg_bg = #fmx rpg_bg
scoreboard players operation #fsp rpg_bg -= #fmn rpg_bg
execute if score #fsp rpg_bg matches 7.. run return run scoreboard players set #fok rpg_bg 0
execute positioned over motion_blocking_no_leaves summon minecraft:marker run function rpg:bossgen/flat/center_y
scoreboard players operation #fdy rpg_bg = #fcy rpg_bg
scoreboard players operation #fdy rpg_bg -= #py rpg_bg
execute if score #fdy rpg_bg matches 25.. run return run scoreboard players set #fok rpg_bg 0
execute if score #fdy rpg_bg matches ..-25 run return run scoreboard players set #fok rpg_bg 0
execute positioned over motion_blocking_no_leaves run summon minecraft:marker ~ ~ ~ {Tags:["rpg.bg.drop","rpg.bg.drop.new"]}
