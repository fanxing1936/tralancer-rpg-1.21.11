function rpg:lufinal/fx/crawl_trail
summon minecraft:marker ~ ~ ~ {Tags:["rpg.lub.trail","rpg.lub.tr_new"]}
scoreboard players set @e[tag=rpg.lub.tr_new] rpg_lub_t 160
tag @e[tag=rpg.lub.tr_new] remove rpg.lub.tr_new
