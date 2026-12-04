execute if score #th_s6 rpg_bg matches 1.. run return 0
scoreboard players set #chk_lair rpg_bg 0
function rpg:bossgen/flat/find
execute if score #fok rpg_bg matches 0 run return 0
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.new,limit=1] run function rpg:bossgen/throne/place_here_6
kill @e[type=minecraft:marker,tag=rpg.bg.drop.new]
