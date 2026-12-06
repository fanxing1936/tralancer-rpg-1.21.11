# 对齐到区块角，从那一点再测：距离 0 就是镇中心；否则再解一次（最多 4 次）
scoreboard players operation #sx rpg_tw = #ex rpg_tw
scoreboard players add #sx rpg_tw 8
scoreboard players operation #sx rpg_tw /= #c16 rpg_tw
scoreboard players operation #sx rpg_tw *= #c16 rpg_tw
scoreboard players operation #sz rpg_tw = #ez rpg_tw
scoreboard players add #sz rpg_tw 8
scoreboard players operation #sz rpg_tw /= #c16 rpg_tw
scoreboard players operation #sz rpg_tw *= #c16 rpg_tw
execute store result storage rpg:town sv.e.x int 1 run scoreboard players get #sx rpg_tw
execute store result storage rpg:town sv.e.z int 1 run scoreboard players get #sz rpg_tw
execute store result storage rpg:town sv.e.x1 int 1 run scoreboard players add #sx rpg_tw 128
execute store result storage rpg:town sv.e.z1 int 1 run scoreboard players add #sz rpg_tw 128
scoreboard players remove #sx rpg_tw 128
scoreboard players remove #sz rpg_tw 128
function rpg:town/w/sv/at with storage rpg:town sv.e
