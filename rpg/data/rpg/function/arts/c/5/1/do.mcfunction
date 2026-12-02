execute if items entity @s weapon.mainhand *[minecraft:custom_data~{wukong_tag:1b}] run function rpg:arts/p/sp_k1/v0
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{power_tag:1b}] run function rpg:arts/p/sp_k1/v1
execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{wukong_tag:1b}] unless items entity @s weapon.mainhand *[minecraft:custom_data~{power_tag:1b}] run function rpg:arts/p/sp_k1/v
