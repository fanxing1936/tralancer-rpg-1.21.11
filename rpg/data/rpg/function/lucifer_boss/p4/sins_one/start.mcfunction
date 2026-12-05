scoreboard players set #sins_one_done rpg_lub 1
scoreboard players set @s rpg_lub_st 1
scoreboard players set @s rpg_lub_sk 48
scoreboard players set @s rpg_lub_t 0
tp @s @e[type=minecraft:marker,tag=rpg.lub.center,limit=1]
data merge entity @s {NoAI:1b}
function rpg:lufinal/vo/say {id:"L20"}
