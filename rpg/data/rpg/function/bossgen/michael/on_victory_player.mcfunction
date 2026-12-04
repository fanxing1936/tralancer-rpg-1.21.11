function rpg:bossgen/michael/check_scent
execute if score #scent rpg_bg matches 0 run return 0
scoreboard players remove @s rpg_assim 20
execute if score @s rpg_assim matches ..-1 run scoreboard players set @s rpg_assim 0
tellraw @s ["",{"text":"〖天使长〗","color":"#FFF2A8","bold":true,"italic":false},{"text":"  天火涤去拂晓之星的余气：同化 −20。","color":"#9C9A94","bold":false,"italic":false}]
