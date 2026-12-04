execute if score @s rpg_bg_id = #h_jacques rpg_bg run return 0
execute if score @s rpg_bg_id = #q1_jacques rpg_bg run return 0
execute if score @s rpg_bg_id = #q2_jacques rpg_bg run return 0
execute if score @s rpg_bg_id = #q3_jacques rpg_bg run return 0
execute if score #q1_jacques rpg_bg matches 0 run return run function rpg:bossgen/b/jacques/enq1
execute if score #q2_jacques rpg_bg matches 0 run return run function rpg:bossgen/b/jacques/enq2
execute if score #q3_jacques rpg_bg matches 0 run return run function rpg:bossgen/b/jacques/enq3
execute if score #req_item rpg_bg matches 1 run tellraw @s ["",{"text":"〖首领调度〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  圣殿大团长雅克队列已满（3/3），请稍后再试。","color":"#9C9A94","bold":false,"italic":false}]
