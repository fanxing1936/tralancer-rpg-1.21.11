# 一个原始锚点（as 它 at 它）：贴地、跟最近的镇中心同号、换正式标签
execute if entity @s[tag=rpg.tw.r.g] positioned ~ 0 ~ positioned over motion_blocking_no_leaves run tp @s ~ ~ ~
scoreboard players operation @s rpg_tw_id = @e[type=minecraft:marker,tag=rpg.tw.ctr,sort=nearest,limit=1] rpg_tw_id
tag @s remove rpg.tw.r
execute if score @s rpg_tw_id matches 0 if entity @s[tag=rpg.tw.r.c] run tag @s add rpg.tw.ec
execute if score @s rpg_tw_id matches 0 run return run tag @s add rpg.tw.empty
tag @s add rpg.tw.a
execute if entity @s[tag=rpg.tw.r.c] run tag @s add rpg.tw.c
execute if entity @s[tag=rpg.tw.r.at.bench] run setblock ~ ~ ~ minecraft:soul_campfire[lit=true]
execute if entity @s[tag=rpg.tw.r.at.church] run tag @s add rpg.tw.at.church
execute if entity @s[tag=rpg.tw.r.at.granary] run tag @s add rpg.tw.at.granary
execute if entity @s[tag=rpg.tw.r.at.farm] run tag @s add rpg.tw.at.farm
execute if entity @s[tag=rpg.tw.r.at.house] run tag @s add rpg.tw.at.house
execute if entity @s[tag=rpg.tw.r.at.rent] run tag @s add rpg.tw.at.rent
execute if entity @s[tag=rpg.tw.r.at.elder] run tag @s add rpg.tw.at.elder
execute if entity @s[tag=rpg.tw.r.at.keep] run tag @s add rpg.tw.at.keep
execute if entity @s[tag=rpg.tw.r.at.street] run tag @s add rpg.tw.at.street
execute if entity @s[tag=rpg.tw.r.at.priest] run tag @s add rpg.tw.at.priest
execute if entity @s[tag=rpg.tw.r.at.tavern] run tag @s add rpg.tw.at.tavern
execute if entity @s[tag=rpg.tw.r.at.plaza] run tag @s add rpg.tw.at.plaza
execute if entity @s[tag=rpg.tw.r.at.grave] run tag @s add rpg.tw.at.grave
execute if entity @s[tag=rpg.tw.r.at.spawn] run tag @s add rpg.tw.at.spawn
execute if entity @s[tag=rpg.tw.r.at.bench] run tag @s add rpg.tw.at.bench
execute if entity @s[tag=rpg.tw.r.at.board] run tag @s add rpg.tw.at.board
execute if entity @s[tag=rpg.tw.r.in.granary] run tag @s add rpg.tw.in.granary
execute if entity @s[tag=rpg.tw.r.in.church] run tag @s add rpg.tw.in.church
execute if entity @s[tag=rpg.tw.r.in.tavern] run tag @s add rpg.tw.in.tavern
execute if entity @s[tag=rpg.tw.r.in.rent] run tag @s add rpg.tw.in.rent
execute if entity @s[tag=rpg.tw.r.in.elder] run tag @s add rpg.tw.in.elder
execute if entity @s[tag=rpg.tw.r.in.priest] run tag @s add rpg.tw.in.priest
execute if entity @s[tag=rpg.tw.r.in.keep] run tag @s add rpg.tw.in.keep
execute if entity @s[tag=rpg.tw.r.in.center] run tag @s add rpg.tw.in.center
# 镇早就建好了（#s 3）才加载到的锚点：只给它放人
scoreboard players set #l3 rpg_tw 0
execute if score @s rpg_tw_id matches 1 if score #s1 rpg_tw matches 3 run scoreboard players set #l3 rpg_tw 1
execute if score @s rpg_tw_id matches 2 if score #s2 rpg_tw matches 3 run scoreboard players set #l3 rpg_tw 1
execute if score @s rpg_tw_id matches 3 if score #s3 rpg_tw matches 3 run scoreboard players set #l3 rpg_tw 1
execute if score @s rpg_tw_id matches 4 if score #s4 rpg_tw matches 3 run scoreboard players set #l3 rpg_tw 1
execute if score @s rpg_tw_id matches 5 if score #s5 rpg_tw matches 3 run scoreboard players set #l3 rpg_tw 1
execute if score @s rpg_tw_id matches 6 if score #s6 rpg_tw matches 3 run scoreboard players set #l3 rpg_tw 1
execute if score @s rpg_tw_id matches 7 if score #s7 rpg_tw matches 3 run scoreboard players set #l3 rpg_tw 1
execute if score @s rpg_tw_id matches 8 if score #s8 rpg_tw matches 3 run scoreboard players set #l3 rpg_tw 1
execute if score @s rpg_tw_id matches 9 if score #s9 rpg_tw matches 3 run scoreboard players set #l3 rpg_tw 1
execute if score @s rpg_tw_id matches 10 if score #s10 rpg_tw matches 3 run scoreboard players set #l3 rpg_tw 1
execute if score @s rpg_tw_id matches 11 if score #s11 rpg_tw matches 3 run scoreboard players set #l3 rpg_tw 1
execute if score @s rpg_tw_id matches 12 if score #s12 rpg_tw matches 3 run scoreboard players set #l3 rpg_tw 1
execute if score @s rpg_tw_id matches 13 if score #s13 rpg_tw matches 3 run scoreboard players set #l3 rpg_tw 1
execute if score @s rpg_tw_id matches 14 if score #s14 rpg_tw matches 3 run scoreboard players set #l3 rpg_tw 1
execute if score @s rpg_tw_id matches 15 if score #s15 rpg_tw matches 3 run scoreboard players set #l3 rpg_tw 1
execute if score @s rpg_tw_id matches 16 if score #s16 rpg_tw matches 3 run scoreboard players set #l3 rpg_tw 1
execute if score @s rpg_tw_id matches 17 if score #s17 rpg_tw matches 3 run scoreboard players set #l3 rpg_tw 1
execute if score @s rpg_tw_id matches 18 if score #s18 rpg_tw matches 3 run scoreboard players set #l3 rpg_tw 1
execute if score @s rpg_tw_id matches 19 if score #s19 rpg_tw matches 3 run scoreboard players set #l3 rpg_tw 1
execute if score @s rpg_tw_id matches 20 if score #s20 rpg_tw matches 3 run scoreboard players set #l3 rpg_tw 1
execute if score #l3 rpg_tw matches 1 run function rpg:town/w/late_ppl
