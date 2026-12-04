advancement revoke @s only rpg:bossgen/use_remains
execute if entity @s[tag=rpg.art.on] unless items entity @s weapon.mainhand *[minecraft:custom_data~{rpg_art:{k:9}}] run return 0
execute if score @s rpg_bg_u matches 1.. run return 0
scoreboard players set @s rpg_bg_u 10
execute unless entity @e[type=minecraft:marker,tag=rpg.bg.throne,distance=..8] run return run tellraw @s ["",{"text":"〖罪之王座〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  需站在对应领主的罪之王座祭坛 8 格内献祭罪仆遗骸。","color":"#9C9A94","bold":false,"italic":false}]
scoreboard players set #offer_kind rpg_bg 1
execute if entity @e[type=minecraft:marker,tag=rpg.bg.throne.1,distance=..8] if items entity @s weapon.* minecraft:bone[minecraft:custom_data~{rpg_bg_remains:1}] run return run function rpg:bossgen/throne/offer_1
execute if entity @e[type=minecraft:marker,tag=rpg.bg.throne.2,distance=..8] if items entity @s weapon.* minecraft:bone[minecraft:custom_data~{rpg_bg_remains:2}] run return run function rpg:bossgen/throne/offer_2
execute if entity @e[type=minecraft:marker,tag=rpg.bg.throne.3,distance=..8] if items entity @s weapon.* minecraft:bone[minecraft:custom_data~{rpg_bg_remains:3}] run return run function rpg:bossgen/throne/offer_3
execute if entity @e[type=minecraft:marker,tag=rpg.bg.throne.4,distance=..8] if items entity @s weapon.* minecraft:bone[minecraft:custom_data~{rpg_bg_remains:4}] run return run function rpg:bossgen/throne/offer_4
execute if entity @e[type=minecraft:marker,tag=rpg.bg.throne.5,distance=..8] if items entity @s weapon.* minecraft:bone[minecraft:custom_data~{rpg_bg_remains:5}] run return run function rpg:bossgen/throne/offer_5
execute if entity @e[type=minecraft:marker,tag=rpg.bg.throne.6,distance=..8] if items entity @s weapon.* minecraft:bone[minecraft:custom_data~{rpg_bg_remains:6}] run return run function rpg:bossgen/throne/offer_6
execute if entity @e[type=minecraft:marker,tag=rpg.bg.throne.7,distance=..8] if items entity @s weapon.* minecraft:bone[minecraft:custom_data~{rpg_bg_remains:7}] run return run function rpg:bossgen/throne/offer_7
tellraw @s ["",{"text":"〖罪之王座〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  你手持的罪仆遗骸不属于这座王座的领主。","color":"#9C9A94","bold":false,"italic":false}]
