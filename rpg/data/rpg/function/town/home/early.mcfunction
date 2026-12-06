# 开局里（as 玩家，还没有故乡）：一抽到国家就定下故乡
function rpg:town/home/pick
execute if score #nat rpg_tw matches -1 run scoreboard players reset @s rpg_tw_home
