scoreboard players operation @s rpg_art_k = #k rpg_art
function rpg:arts/mirror/one
execute if score #k rpg_art matches 1..5 run function rpg:arts/req
