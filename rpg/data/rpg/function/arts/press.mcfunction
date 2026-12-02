scoreboard players operation #do rpg_art = @s rpg_art_do
scoreboard players set @s rpg_art_do 0
scoreboard players enable @s rpg_art_do
execute if score #do rpg_art matches 11 run function rpg:arts/learn/1
execute if score #do rpg_art matches 12 run function rpg:arts/learn/2
execute if score #do rpg_art matches 13 run function rpg:arts/learn/3
execute if score #do rpg_art matches 14 run function rpg:arts/learn/4
execute if score #do rpg_art matches 15 run function rpg:arts/learn/5
execute if score #do rpg_art matches 16 run function rpg:arts/learn/6
execute if score #do rpg_art matches 17 run function rpg:arts/learn/7
function rpg:arts/page/show
