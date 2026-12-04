kill @e[type=minecraft:marker,tag=rpg.bg.drop.michael]
scoreboard players operation #chk_lair rpg_bg = #lair_michael rpg_bg
function rpg:bossgen/flat/find_michael
execute if score #fok rpg_bg matches 1 run return run function rpg:bossgen/b/michael/omen_begin
scoreboard players add #retry_michael rpg_bg 1
execute if score #retry_michael rpg_bg matches 3.. run return run function rpg:bossgen/b/michael/place_abort
scoreboard players set #st_michael rpg_bg 1
scoreboard players set #tm_michael rpg_bg 30
execute if score #retry_ov rpg_bg matches 1.. run scoreboard players operation #tm_michael rpg_bg = #retry_ov rpg_bg
execute if score #item_michael rpg_bg matches 1 run tellraw @s ["",{"text":"〖首领调度〗","color":"#C9A646","bold":true,"italic":false},{"text":"  附近暂时找不到足够的平地，30 秒后重试。","color":"#9C9A94","bold":false,"italic":false}]
