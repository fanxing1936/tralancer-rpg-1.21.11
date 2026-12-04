execute if score #outpost_built rpg_bg matches 1.. run return 0
execute positioned 0 ~ 0 if entity @s[distance=..256] run return 0
scoreboard players set #chk_lair rpg_bg 0
function rpg:bossgen/flat/find
execute if score #fok rpg_bg matches 0 run return 0
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.new,limit=1] run function rpg:bossgen/jacques/outpost_place_here
kill @e[type=minecraft:marker,tag=rpg.bg.drop.new]
