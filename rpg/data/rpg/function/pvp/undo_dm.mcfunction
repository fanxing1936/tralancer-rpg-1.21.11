advancement revoke @s only rpg:pvp/dm
execute unless entity @s[tag=rpg.dm] run return 0
function rpg:pvp/undo
scoreboard players set @s rpg_hud_hold 40
title @s actionbar ["",{"text":"同阵营不伤友军","color":"#797979","bold":false,"italic":false}]
