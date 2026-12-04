execute unless score #nat_usurper rpg_bg matches 1 run return 0
scoreboard players set #pc rpg_bg 0
execute as @a[distance=..40,gamemode=!spectator,gamemode=!creative] run scoreboard players add #pc rpg_bg 1
execute if score #pc rpg_bg matches ..1 run return run function rpg:bossgen/b/usurper/shield_0
execute if score #pc rpg_bg matches 2 run return run function rpg:bossgen/b/usurper/shield_2
execute if score #pc rpg_bg matches 3 run return run function rpg:bossgen/b/usurper/shield_3
function rpg:bossgen/b/usurper/shield_4
