scoreboard players remove @s rpg_heresy 5
execute if score @s rpg_heresy matches ..-1 run scoreboard players set @s rpg_heresy 0
function rpg:bossgen/heresy/sync
