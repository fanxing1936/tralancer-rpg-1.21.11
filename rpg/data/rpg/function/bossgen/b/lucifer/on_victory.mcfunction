execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run kill @e[tag=rpg.bg.fx,distance=..64]
execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] run function rpg:bossgen/lucifer/on_victory_extra
execute unless score #nat_lucifer rpg_bg matches 1 run return 0
execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] as @a[distance=..48,gamemode=!spectator] run function rpg:bossgen/b/lucifer/nat_bonus
function rpg:bossgen/b/lucifer/fight_end
