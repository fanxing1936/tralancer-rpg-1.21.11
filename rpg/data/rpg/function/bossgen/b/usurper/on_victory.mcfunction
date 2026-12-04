execute at @e[type=minecraft:marker,tag=rpg.usb.center,limit=1] run kill @e[tag=rpg.bg.fx,distance=..64]
execute if score #vacant rpg_bg matches 1 run function rpg:bossgen/usurper/vacancy_win
execute unless score #nat_usurper rpg_bg matches 1 run return 0
execute at @e[type=minecraft:marker,tag=rpg.usb.center,limit=1] as @a[distance=..48,gamemode=!spectator] run function rpg:bossgen/b/usurper/nat_bonus
function rpg:bossgen/b/usurper/fight_end
