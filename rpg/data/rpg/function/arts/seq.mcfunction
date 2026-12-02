execute if score @s rpg_art_cnt matches 1 run return run function rpg:arts/seq/one
execute if score @s rpg_art_sd matches 0 run return run function rpg:arts/seq/fresh
execute if score #d rpg_art = @s rpg_art_sd run return run scoreboard players add @s rpg_art_sq 1
function rpg:arts/seq/fresh
