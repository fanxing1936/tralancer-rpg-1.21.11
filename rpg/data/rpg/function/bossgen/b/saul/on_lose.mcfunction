execute unless score #nat_saul rpg_bg matches 1 run return 0
execute at @e[type=minecraft:marker,tag=rpg.slb.center,limit=1] run tellraw @a[distance=..64] ["",{"text":"〖扫罗〗","color":"#E6DFCF","bold":true,"italic":false},{"text":"  「今天的课就到这里。」","color":"#9C9A94","bold":false,"italic":false}]
execute at @e[type=minecraft:marker,tag=rpg.slb.center,limit=1] run function rpg:bossgen/b/saul/retreat_fx
execute at @e[type=minecraft:marker,tag=rpg.slb.center,limit=1] run kill @e[tag=rpg.bg.fx,distance=..64]
execute as @a if score @s rpg_bg_id = #h_saul rpg_bg run function rpg:bossgen/b/saul/host_lose
function rpg:bossgen/b/saul/fight_end
