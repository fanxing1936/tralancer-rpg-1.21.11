execute unless score #nat_pope rpg_bg matches 1 run return 0
execute at @e[type=minecraft:marker,tag=rpg.pf.center,limit=1] run tellraw @a[distance=..64] ["",{"text":"〖教廷〗","color":"#FFD85A","bold":true,"italic":false},{"text":"  「逐出圣座。审判尚未结束。」","color":"#9C9A94","bold":false,"italic":false}]
execute at @e[type=minecraft:marker,tag=rpg.pf.center,limit=1] run function rpg:bossgen/b/pope/retreat_fx
execute at @e[type=minecraft:marker,tag=rpg.pf.center,limit=1] run kill @e[tag=rpg.bg.fx,distance=..64]
execute as @a if score @s rpg_bg_id = #h_pope rpg_bg run function rpg:bossgen/b/pope/host_lose
function rpg:bossgen/b/pope/fight_end
