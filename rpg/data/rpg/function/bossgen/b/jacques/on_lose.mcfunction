execute unless score #nat_jacques rpg_bg matches 1 run return 0
execute at @e[type=minecraft:marker,tag=rpg.jqb.center,limit=1] run tellraw @a[distance=..64] ["",{"text":"〖圣殿〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  「异端已判有罪。圣殿不会遗忘。」","color":"#9C9A94","bold":false,"italic":false}]
execute at @e[type=minecraft:marker,tag=rpg.jqb.center,limit=1] run function rpg:bossgen/b/jacques/retreat_fx
execute at @e[type=minecraft:marker,tag=rpg.jqb.center,limit=1] run kill @e[tag=rpg.bg.fx,distance=..64]
execute as @a if score @s rpg_bg_id = #h_jacques rpg_bg run function rpg:bossgen/b/jacques/host_lose
function rpg:bossgen/b/jacques/fight_end
