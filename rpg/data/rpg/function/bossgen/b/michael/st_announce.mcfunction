scoreboard players remove #tm_michael rpg_bg 1
execute if score #tm_michael rpg_bg matches 1.. run return 0
execute as @a if score @s rpg_bg_id = #h_michael rpg_bg run return run function rpg:bossgen/b/michael/do_spawn
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.michael,limit=1] if entity @a[distance=..64,gamemode=!spectator] run return run function rpg:bossgen/b/michael/do_spawn
function rpg:bossgen/b/michael/omen_cancel
