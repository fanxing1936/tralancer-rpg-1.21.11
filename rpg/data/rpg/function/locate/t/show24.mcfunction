# 显示 湖畔庄园（建好的）：坐标装进 storage 再走宏
execute store result storage rpg:locate m.x int 1 run scoreboard players get #x24 rpg_tw
execute store result storage rpg:locate m.z int 1 run scoreboard players get #z24 rpg_tw
data modify storage rpg:locate m.d set value ""
execute if score #mode rpg_loc matches 1 run function rpg:locate/dist
function rpg:locate/t/line24 with storage rpg:locate m
