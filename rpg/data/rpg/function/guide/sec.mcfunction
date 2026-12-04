schedule function rpg:guide/sec 20t replace
scoreboard players enable @a rpg_gd_do
execute as @a[scores={rpg_gd_do=1..}] at @s run function rpg:guide/do
scoreboard players add #t rpg_gd 1
execute if score #t rpg_gd matches 180.. run function rpg:guide/goal_all
function rpg:guide/hooks/sec
