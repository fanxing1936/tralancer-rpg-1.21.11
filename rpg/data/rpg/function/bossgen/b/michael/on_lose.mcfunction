execute if score #pro rpg_mk matches 1 run return 0
execute unless score #nat_michael rpg_bg matches 1 run return 0
execute at @e[type=minecraft:marker,tag=rpg.mkb.center,limit=1,predicate=!rpg:in_prologue] run tellraw @a[distance=..64] ["",{"text":"〖天使长〗","color":"#FFF2A8","bold":true,"italic":false},{"text":"  「你还不配被审判。」","color":"#9C9A94","bold":false,"italic":false}]
execute at @e[type=minecraft:marker,tag=rpg.mkb.center,limit=1,predicate=!rpg:in_prologue] run function rpg:bossgen/b/michael/retreat_fx
execute at @e[type=minecraft:marker,tag=rpg.mkb.center,limit=1,predicate=!rpg:in_prologue] run kill @e[tag=rpg.bg.fx,distance=..64]
execute as @a if score @s rpg_bg_id = #h_michael rpg_bg run function rpg:bossgen/b/michael/host_lose
function rpg:bossgen/b/michael/fight_end
