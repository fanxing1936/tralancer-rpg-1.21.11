scoreboard players set #req_ok rpg_bg 2
scoreboard players operation #q3_usurper rpg_bg = @s rpg_bg_id
scoreboard players operation #qv3_usurper rpg_bg = #req_via rpg_bg
scoreboard players operation #ql3_usurper rpg_bg = #req_lair rpg_bg
scoreboard players operation #qi3_usurper rpg_bg = #req_item rpg_bg
tellraw @s ["",{"text":"〖首领调度〗","color":"#C9A646","bold":true,"italic":false},{"text":"  当前已有一场篡夺者 达里奥·所罗门战，你已进入队列（第 3 / 3 位）。","color":"#9C9A94","bold":false,"italic":false}]
