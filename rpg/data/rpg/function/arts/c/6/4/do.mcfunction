execute if entity @s[nbt={active_effects:[{id:"minecraft:night_vision",amplifier:4b}]}] run scoreboard players add #cb rpg_art 50
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{mammon_tag:1b}] run function rpg:arts/p/bw_k4/v0
execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{mammon_tag:1b}] run function rpg:arts/p/bw_k4/v
