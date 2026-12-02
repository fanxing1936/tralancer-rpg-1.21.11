execute if score @s rpg_art_sp matches 1.. if score @s rpg_art_sp <= #now rpg_art run function rpg:arts/stonecast
function rpg:arts/cls/mainhand
function rpg:arts/cls/offhand
execute if score #m rpg_art matches 0 if score #o rpg_art matches 0 run return run function rpg:arts/off/none
# 上一刻主手 / 副手的类别这一刻对调了 = 按了 F
execute if score #o rpg_art = @s rpg_art_mc if score #m rpg_art = @s rpg_art_oc unless score #m rpg_art = #o rpg_art run function rpg:arts/fpress
scoreboard players operation @s rpg_art_mc = #m rpg_art
scoreboard players operation @s rpg_art_oc = #o rpg_art
