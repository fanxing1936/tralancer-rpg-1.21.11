execute if entity @s[nbt={active_effects:[{id:"minecraft:night_vision",amplifier:4b}]}] run scoreboard players add #cb rpg_art 50
playsound minecraft:entity.arrow.shoot player @a[distance=..16] ~ ~ ~ 1 1.2
function rpg:arts/p/bw_k1/go
execute rotated ~180 0 run function rpg:arts/p/bw_k1l/go
effect give @s minecraft:slow_falling 1 0 true
