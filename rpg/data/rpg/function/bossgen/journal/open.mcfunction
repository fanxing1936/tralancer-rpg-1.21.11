scoreboard players enable @s rpg_x_do
scoreboard players add @s rpg_bg_met 0
execute store result storage rpg:bossgen j.met int 1 run scoreboard players get @s rpg_bg_met
function rpg:bossgen/journal/page_m with storage rpg:bossgen j
