execute unless score #nat_usurper rpg_bg matches 1 run return 0
execute at @e[type=minecraft:marker,tag=rpg.usb.center,limit=1] run tellraw @a[distance=..64] ["",{"text":"〖篡夺者〗","color":"#D596F2","bold":true,"italic":false},{"text":"  「这把椅子，还是归我。」","color":"#9C9A94","bold":false,"italic":false}]
execute at @e[type=minecraft:marker,tag=rpg.usb.center,limit=1] run function rpg:bossgen/b/usurper/retreat_fx
execute at @e[type=minecraft:marker,tag=rpg.usb.center,limit=1] run kill @e[tag=rpg.bg.fx,distance=..64]
execute as @a if score @s rpg_bg_id = #h_usurper rpg_bg run function rpg:bossgen/b/usurper/host_lose
function rpg:bossgen/b/usurper/fight_end
