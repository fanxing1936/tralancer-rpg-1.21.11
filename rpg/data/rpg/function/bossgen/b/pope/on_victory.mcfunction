execute at @e[type=minecraft:marker,tag=rpg.pf.center,limit=1] run kill @e[tag=rpg.bg.fx,distance=..64]
execute at @e[type=minecraft:marker,tag=rpg.pf.center,limit=1] as @a[distance=..48,gamemode=!spectator] run function rpg:bossgen/heresy/clear
function rpg:bossgen/usurper/vacancy_start
execute unless score #nat_pope rpg_bg matches 1 run return 0
execute at @e[type=minecraft:marker,tag=rpg.pf.center,limit=1] as @a[distance=..48,gamemode=!spectator] run function rpg:bossgen/b/pope/nat_bonus
function rpg:bossgen/b/pope/fight_end
