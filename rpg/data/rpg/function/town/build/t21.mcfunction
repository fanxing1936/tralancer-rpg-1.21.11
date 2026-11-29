# 孤堡（教廷前哨 · 审判官驻地）：positioned 镇中心 y=0；宏参数 sfx、var
$scoreboard players set #var rpg_tw $(var)
summon minecraft:marker ~ 0 ~ {Tags:["rpg.tw.a","rpg.tw.c","rpg.tw.lm","rpg.tw.new"]}
execute positioned ~0 0 ~65 positioned over motion_blocking_no_leaves run tp @e[type=minecraft:marker,tag=rpg.tw.c,tag=rpg.tw.new] ~ ~ ~
execute positioned ~0 0 ~65 positioned over motion_blocking_no_leaves run function rpg:town/lm/fort
execute as @e[type=minecraft:marker,tag=rpg.tw.c,tag=rpg.tw.new,limit=1] store result score #sx21 rpg_tw run data get entity @s Pos[0]
execute as @e[type=minecraft:marker,tag=rpg.tw.c,tag=rpg.tw.new,limit=1] store result score #sy21 rpg_tw run data get entity @s Pos[1]
execute as @e[type=minecraft:marker,tag=rpg.tw.c,tag=rpg.tw.new,limit=1] store result score #sz21 rpg_tw run data get entity @s Pos[2]
scoreboard players set @e[type=minecraft:marker,tag=rpg.tw.new] rpg_tw_id 21
tag @e[type=minecraft:marker,tag=rpg.tw.new] remove rpg.tw.new
