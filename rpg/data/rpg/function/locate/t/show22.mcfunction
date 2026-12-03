# 显示 孤堡（建好的）：坐标装进 storage 再走宏
execute store result storage rpg:locate m.x int 1 run scoreboard players get #x22 rpg_tw
execute store result storage rpg:locate m.z int 1 run scoreboard players get #z22 rpg_tw
data modify storage rpg:locate m.d set value ""
execute if score #mode rpg_loc matches 1 run function rpg:locate/dist
function rpg:locate/t/line22 with storage rpg:locate m
