# 显示 以马忤斯（建好的）：坐标装进 storage 再走宏
execute store result storage rpg:locate m.x int 1 run scoreboard players get #x20 rpg_tw
execute store result storage rpg:locate m.z int 1 run scoreboard players get #z20 rpg_tw
data modify storage rpg:locate m.d set value ""
execute if score #mode rpg_loc matches 1 run function rpg:locate/dist
scoreboard players operation #t rpg_loc = #x20 rpg_tw
scoreboard players remove #t rpg_loc 129
execute store result storage rpg:locate m.cx int 1 run scoreboard players get #t rpg_loc
scoreboard players operation #t rpg_loc = #z20 rpg_tw
scoreboard players remove #t rpg_loc 153
execute store result storage rpg:locate m.cz int 1 run scoreboard players get #t rpg_loc
function rpg:locate/t/line20 with storage rpg:locate m
function rpg:locate/t/camp20 with storage rpg:locate m
