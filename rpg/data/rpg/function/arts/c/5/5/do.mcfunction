execute if items entity @s weapon.mainhand *[minecraft:custom_data~{michael_spine_tag:1b}] run function rpg:arts/p/sp_k5/v0
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{lucifer_tag:1b}] run function rpg:arts/p/sp_k5/v1
execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{michael_spine_tag:1b}] unless items entity @s weapon.mainhand *[minecraft:custom_data~{lucifer_tag:1b}] run function rpg:arts/p/sp_k5/v
