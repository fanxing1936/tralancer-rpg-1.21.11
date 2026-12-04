# 先放走的人（as 玩家）：故乡建好了没有
execute store result storage rpg:town h.i int 1 run scoreboard players get @s rpg_tw_home
function rpg:town/home/pend_m with storage rpg:town h
