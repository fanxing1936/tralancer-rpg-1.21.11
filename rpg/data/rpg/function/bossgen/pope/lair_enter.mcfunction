execute if score @s rpg_bg_cd_pope > #now rpg_bg run return 0
execute at @e[type=minecraft:marker,tag=rpg.bg.cathedral,limit=1] run summon minecraft:marker ~ ~ ~ {Tags:["rpg.bg.drop","rpg.bg.drop.new"]}
scoreboard players set #req_via rpg_bg 3
scoreboard players set #req_lair rpg_bg 1
scoreboard players set #req_item rpg_bg 0
scoreboard players set #req_fxn rpg_bg 1
scoreboard players set #req_at_mark rpg_bg 1
function rpg:bossgen/b/pope/request
execute unless score #req_ok rpg_bg matches 1 run kill @e[type=minecraft:marker,tag=rpg.bg.drop.new]
