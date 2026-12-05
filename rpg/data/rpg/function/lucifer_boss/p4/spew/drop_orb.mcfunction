scoreboard players add #orb_n rpg_lub 1
summon minecraft:marker ~ ~ ~ {Tags:["rpg.lub.vorb","rpg.lub.vo_new"]}
scoreboard players set @e[tag=rpg.lub.vo_new] rpg_lub_t 40
execute as @e[tag=rpg.lub.vo_new,limit=1] at @s run function rpg:lucifer_boss/p4/spew/fx_orb
tag @e[tag=rpg.lub.vo_new] remove rpg.lub.vo_new
