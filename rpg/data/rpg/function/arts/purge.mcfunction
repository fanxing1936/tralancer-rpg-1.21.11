execute if entity @s[tag=!rpg.art.on] if items entity @s container.* *[minecraft:custom_data~{rpg_art:{}}] run clear @s *[minecraft:custom_data~{rpg_art:{}}]
execute if entity @s[tag=!rpg.art.on] if items entity @s weapon.offhand *[minecraft:custom_data~{rpg_art:{}}] run item replace entity @s weapon.offhand with minecraft:air
execute if entity @s[tag=rpg.art.on] if items entity @s inventory.* *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/purge_inv
execute if entity @s[tag=rpg.art.on] run function rpg:arts/purge_sid_go
