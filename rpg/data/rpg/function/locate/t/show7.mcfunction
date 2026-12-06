# 显示 哈马：坐标装进 storage 再走宏
execute store result storage rpg:locate m.x int 1 run scoreboard players get #x7 rpg_tw
execute store result storage rpg:locate m.z int 1 run scoreboard players get #z7 rpg_tw
data modify storage rpg:locate m.d set value ""
data modify storage rpg:locate m.st set value "  还没有人去过"
execute if score #s7 rpg_tw matches 3 run data modify storage rpg:locate m.st set value ""
execute if score #mode rpg_loc matches 1 run function rpg:locate/dist
function rpg:locate/t/line7 with storage rpg:locate m
