# 湖畔庄园（边缘者的网络藏在这里）：positioned 镇中心 y=0；宏参数 sfx、var
$scoreboard players set #var rpg_tw $(var)
summon minecraft:marker ~ 0 ~ {Tags:["rpg.tw.a","rpg.tw.c","rpg.tw.lm","rpg.tw.new"]}
execute positioned ~0 0 ~49 positioned over motion_blocking_no_leaves run tp @e[type=minecraft:marker,tag=rpg.tw.c,tag=rpg.tw.new] ~ ~ ~
execute as @e[type=minecraft:marker,tag=rpg.tw.c,tag=rpg.tw.new,limit=1] store result score #sx24 rpg_tw run data get entity @s Pos[0]
execute as @e[type=minecraft:marker,tag=rpg.tw.c,tag=rpg.tw.new,limit=1] store result score #sy24 rpg_tw run data get entity @s Pos[1]
execute as @e[type=minecraft:marker,tag=rpg.tw.c,tag=rpg.tw.new,limit=1] store result score #sz24 rpg_tw run data get entity @s Pos[2]
scoreboard players set @e[type=minecraft:marker,tag=rpg.tw.new] rpg_tw_id 24
tag @e[type=minecraft:marker,tag=rpg.tw.new] remove rpg.tw.new
