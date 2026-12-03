# 显示 雅谢（建好的）：坐标装进 storage 再走宏
execute store result storage rpg:locate m.x int 1 run scoreboard players get #x15 rpg_tw
execute store result storage rpg:locate m.z int 1 run scoreboard players get #z15 rpg_tw
data modify storage rpg:locate m.d set value ""
execute if score #mode rpg_loc matches 1 run function rpg:locate/dist
scoreboard players operation #t rpg_loc = #x15 rpg_tw
scoreboard players remove #t rpg_loc 26
execute store result storage rpg:locate m.cx int 1 run scoreboard players get #t rpg_loc
scoreboard players operation #t rpg_loc = #z15 rpg_tw
scoreboard players remove #t rpg_loc 198
execute store result storage rpg:locate m.cz int 1 run scoreboard players get #t rpg_loc
function rpg:locate/t/line15 with storage rpg:locate m
function rpg:locate/t/camp15 with storage rpg:locate m
