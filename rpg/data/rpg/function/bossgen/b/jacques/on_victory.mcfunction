execute at @e[type=minecraft:marker,tag=rpg.jqb.center,limit=1] run kill @e[tag=rpg.bg.fx,distance=..64]
execute at @e[type=minecraft:marker,tag=rpg.jqb.center,limit=1] as @a[distance=..48,gamemode=!spectator] run function rpg:bossgen/heresy/sub_5
execute unless score #nat_jacques rpg_bg matches 1 run return 0
execute at @e[type=minecraft:marker,tag=rpg.jqb.center,limit=1] as @a[distance=..48,gamemode=!spectator] run function rpg:bossgen/b/jacques/nat_bonus
function rpg:bossgen/b/jacques/fight_end
