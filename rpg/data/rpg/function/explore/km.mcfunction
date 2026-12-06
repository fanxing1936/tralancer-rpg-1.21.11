scoreboard players remove @s rpg_xd 100000
scoreboard players add @s rpg_x_pt 5
scoreboard players add @s rpg_ex_xp 5
function rpg:explore/milestone
scoreboard players set @s rpg_hud_hold 40
title @s actionbar ["",{"text":"又走了一千格　","color":"#9C9A94","bold":false,"italic":false},{"text":"探索点 +5","color":"#C9A646","bold":false,"italic":false}]
