advancement revoke @s only rpg:panel/head_use
execute if entity @s[tag=rpg.art.on] unless items entity @s weapon.mainhand *[minecraft:custom_data~{rpg_art:{k:9}}] run return 0
execute unless score @s rpg_panel_u matches 1.. run function rpg:panel/open
scoreboard players set @s rpg_panel_u 6
