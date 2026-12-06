# (#u 东, #v 北) → #pa（菱形角，北 0、东 1000、南 2000、西 3000）
scoreboard players operation #au rpg_tw = #u rpg_tw
execute if score #au rpg_tw matches ..-1 run scoreboard players operation #au rpg_tw *= #cm1 rpg_tw
scoreboard players operation #av rpg_tw = #v rpg_tw
execute if score #av rpg_tw matches ..-1 run scoreboard players operation #av rpg_tw *= #cm1 rpg_tw
scoreboard players operation #den rpg_tw = #au rpg_tw
scoreboard players operation #den rpg_tw += #av rpg_tw
execute if score #u rpg_tw matches 0.. if score #v rpg_tw matches 1.. run return run function rpg:town/w/sv/pq0
execute if score #u rpg_tw matches 1.. if score #v rpg_tw matches ..0 run return run function rpg:town/w/sv/pq1
execute if score #u rpg_tw matches ..0 if score #v rpg_tw matches ..-1 run return run function rpg:town/w/sv/pq2
function rpg:town/w/sv/pq3
