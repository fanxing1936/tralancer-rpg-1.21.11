scoreboard players set #rg_n rpg_art 32
playsound minecraft:item.trident.return player @a[distance=..16] ~ ~ ~ 1 1.2
function rpg:arts/p/sp_s5b/step
tag @e[tag=rpg.art.hit] remove rpg.art.hit
