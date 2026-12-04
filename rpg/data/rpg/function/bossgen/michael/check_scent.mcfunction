scoreboard players set #scent rpg_bg 0
execute if score @s rpg_pact matches 1 run scoreboard players set #scent rpg_bg 1
execute if entity @s[tag=rpg.fallen] run scoreboard players set #scent rpg_bg 1
execute if score @s rpg_assim matches 50.. run scoreboard players set #scent rpg_bg 1
execute if items entity @s container.* minecraft:echo_shard[minecraft:custom_data~{rpg_sealed:1b,rpg_lord:1}] run scoreboard players set #scent rpg_bg 1
execute if items entity @s weapon.offhand minecraft:echo_shard[minecraft:custom_data~{rpg_sealed:1b,rpg_lord:1}] run scoreboard players set #scent rpg_bg 1
