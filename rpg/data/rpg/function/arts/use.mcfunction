advancement revoke @s only rpg:arts/use
execute unless entity @s[tag=rpg.art.on] run return 0
execute store result score #now rpg_art run time query gametime
scoreboard players operation #g rpg_art = #now rpg_art
scoreboard players remove #g rpg_art 1
execute if score @s rpg_art_ut >= #g rpg_art run return run scoreboard players operation @s rpg_art_ut = #now rpg_art
scoreboard players operation @s rpg_art_ut = #now rpg_art
scoreboard players set #k rpg_art 0
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{rpg_art:{k:1}}] run scoreboard players set #k rpg_art 1
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{rpg_art:{k:2}}] run scoreboard players set #k rpg_art 2
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{rpg_art:{k:3}}] run scoreboard players set #k rpg_art 3
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{rpg_art:{k:4}}] run scoreboard players set #k rpg_art 4
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{rpg_art:{k:5}}] run scoreboard players set #k rpg_art 5
execute if score #k rpg_art matches 1..5 run function rpg:arts/req
