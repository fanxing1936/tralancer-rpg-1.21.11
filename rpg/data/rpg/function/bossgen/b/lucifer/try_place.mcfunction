kill @e[type=minecraft:marker,tag=rpg.bg.drop.lucifer]
scoreboard players operation #chk_lair rpg_bg = #lair_lucifer rpg_bg
function rpg:bossgen/flat/find_volcano
execute if score #fok rpg_bg matches 1 run return run function rpg:bossgen/b/lucifer/omen_begin
scoreboard players add #retry_lucifer rpg_bg 1
execute if score #retry_lucifer rpg_bg matches 3.. run return run function rpg:bossgen/b/lucifer/place_abort
scoreboard players set #st_lucifer rpg_bg 1
scoreboard players set #tm_lucifer rpg_bg 30
execute if score #retry_ov rpg_bg matches 1.. run scoreboard players operation #tm_lucifer rpg_bg = #retry_ov rpg_bg
execute if score #item_lucifer rpg_bg matches 1 run tellraw @s ["",{"text":"〖首领调度〗","color":"#C9A646","bold":true,"italic":false},{"text":"  附近暂时找不到足够的平地，30 秒后重试。","color":"#9C9A94","bold":false,"italic":false}]
