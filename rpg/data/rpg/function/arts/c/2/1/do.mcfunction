playsound minecraft:entity.enderman.teleport player @a[distance=..16] ~ ~ ~ 0.6 1.6
playsound minecraft:entity.player.attack.sweep player @a[distance=..16] ~ ~ ~ 0.8 1.6
function rpg:arts/p/dg_k1/go
execute if score #mx_go rpg_art matches 0 run function rpg:arts/p/dg_k1b/go
