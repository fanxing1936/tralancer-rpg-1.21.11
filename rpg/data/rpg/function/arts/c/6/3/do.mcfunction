execute if entity @s[nbt={active_effects:[{id:"minecraft:night_vision",amplifier:4b}]}] run scoreboard players add #cb rpg_art 50
playsound minecraft:entity.arrow.shoot player @a[distance=..16] ~ ~ ~ 1 1.2
function rpg:arts/p/bw_k3/go
