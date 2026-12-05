scoreboard players set @s rpg_lub_st 1
scoreboard players set @s rpg_lub_sk 34
scoreboard players set @s rpg_lub_t 0
data merge entity @s {NoAI:1b}
kill @e[type=minecraft:marker,tag=rpg.lub.corrupt_c]
summon minecraft:marker ~ ~ ~ {Tags:["rpg.lub.corrupt_c"]}
function rpg:lufinal/fx/corrupt/start {r:12}
