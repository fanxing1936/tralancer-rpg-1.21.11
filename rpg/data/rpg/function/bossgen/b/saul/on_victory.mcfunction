execute at @e[type=minecraft:marker,tag=rpg.slb.center,limit=1] run kill @e[tag=rpg.bg.fx,distance=..64]
execute unless score #nat_saul rpg_bg matches 1 run return 0
execute at @e[type=minecraft:marker,tag=rpg.slb.center,limit=1] as @a[distance=..48,gamemode=!spectator] run function rpg:bossgen/b/saul/nat_bonus
function rpg:bossgen/b/saul/fight_end
