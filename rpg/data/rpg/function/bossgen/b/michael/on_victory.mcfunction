execute if score #pro rpg_mk matches 1 run return 0
execute at @e[type=minecraft:marker,tag=rpg.mkb.center,limit=1,predicate=!rpg:in_prologue] run kill @e[tag=rpg.bg.fx,distance=..64]
tag @a remove rpg.bg.mic_feather
execute at @e[type=minecraft:marker,tag=rpg.mkb.center,limit=1,predicate=!rpg:in_prologue] as @a[distance=..48,gamemode=!spectator] run function rpg:bossgen/michael/on_victory_player
execute unless score #nat_michael rpg_bg matches 1 run return 0
execute at @e[type=minecraft:marker,tag=rpg.mkb.center,limit=1,predicate=!rpg:in_prologue] as @a[distance=..48,gamemode=!spectator] run function rpg:bossgen/b/michael/nat_bonus
function rpg:bossgen/b/michael/fight_end
