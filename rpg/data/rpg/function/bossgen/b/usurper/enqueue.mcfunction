execute if score @s rpg_bg_id = #h_usurper rpg_bg run return 0
execute if score @s rpg_bg_id = #q1_usurper rpg_bg run return 0
execute if score @s rpg_bg_id = #q2_usurper rpg_bg run return 0
execute if score @s rpg_bg_id = #q3_usurper rpg_bg run return 0
execute if score #q1_usurper rpg_bg matches 0 run return run function rpg:bossgen/b/usurper/enq1
execute if score #q2_usurper rpg_bg matches 0 run return run function rpg:bossgen/b/usurper/enq2
execute if score #q3_usurper rpg_bg matches 0 run return run function rpg:bossgen/b/usurper/enq3
execute if score #req_item rpg_bg matches 1 run tellraw @s ["",{"text":"〖首领调度〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  篡夺者 达里奥·所罗门队列已满（3/3），请稍后再试。","color":"#9C9A94","bold":false,"italic":false}]
