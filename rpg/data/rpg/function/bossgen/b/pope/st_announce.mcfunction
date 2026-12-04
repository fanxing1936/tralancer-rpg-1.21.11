scoreboard players remove #tm_pope rpg_bg 1
execute if score #tm_pope rpg_bg matches 1.. run return 0
execute as @a if score @s rpg_bg_id = #h_pope rpg_bg run return run function rpg:bossgen/b/pope/do_spawn
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.pope,limit=1] if entity @a[distance=..64,gamemode=!spectator] run return run function rpg:bossgen/b/pope/do_spawn
function rpg:bossgen/b/pope/omen_cancel
