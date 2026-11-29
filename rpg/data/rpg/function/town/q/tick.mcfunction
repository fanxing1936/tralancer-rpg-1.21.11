# 建镇队列：每刻做一批（#qs 0 空闲）
execute unless score #qs rpg_tw matches 1.. run return 0
schedule function rpg:town/q/tick 1t
execute if score #qs rpg_tw matches 1 run return run function rpg:town/q/s1 with storage rpg:town m
execute if score #qs rpg_tw matches 2 run return run function rpg:town/q/s2
execute if score #qs rpg_tw matches 3 run return run function rpg:town/q/s3 with storage rpg:town m
execute if score #qs rpg_tw matches 4 run return run function rpg:town/q/s4
