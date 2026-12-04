execute unless score #nat_lucifer rpg_bg matches 1 run return 0
execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run tellraw @a[distance=..64] ["",{"text":"〖撒旦出坑〗","color":"#5FD68C","bold":true,"italic":false},{"text":"  「你还会回来的，你们都会。」","color":"#9C9A94","bold":false,"italic":false}]
execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run function rpg:bossgen/b/lucifer/retreat_fx
execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run kill @e[tag=rpg.bg.fx,distance=..64]
execute as @a if score @s rpg_bg_id = #h_lucifer rpg_bg run function rpg:bossgen/b/lucifer/host_lose
function rpg:bossgen/b/lucifer/fight_end
