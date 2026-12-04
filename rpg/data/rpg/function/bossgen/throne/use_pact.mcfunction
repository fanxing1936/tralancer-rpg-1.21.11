execute if score @s rpg_bg_u matches 1.. run return 0
scoreboard players set @s rpg_bg_u 10
scoreboard players set #offer_kind rpg_bg 2
execute if entity @e[type=minecraft:marker,tag=rpg.bg.throne.1,distance=..8] if items entity @s weapon.* minecraft:enchanted_book[minecraft:custom_data~{pact_tag:1b,pact:1},!minecraft:custom_data~{pact_signed:1b}] run return run function rpg:bossgen/throne/offer_1
execute if entity @e[type=minecraft:marker,tag=rpg.bg.throne.2,distance=..8] if items entity @s weapon.* minecraft:enchanted_book[minecraft:custom_data~{pact_tag:1b,pact:2},!minecraft:custom_data~{pact_signed:1b}] run return run function rpg:bossgen/throne/offer_2
execute if entity @e[type=minecraft:marker,tag=rpg.bg.throne.3,distance=..8] if items entity @s weapon.* minecraft:enchanted_book[minecraft:custom_data~{pact_tag:1b,pact:3},!minecraft:custom_data~{pact_signed:1b}] run return run function rpg:bossgen/throne/offer_3
execute if entity @e[type=minecraft:marker,tag=rpg.bg.throne.4,distance=..8] if items entity @s weapon.* minecraft:enchanted_book[minecraft:custom_data~{pact_tag:1b,pact:4},!minecraft:custom_data~{pact_signed:1b}] run return run function rpg:bossgen/throne/offer_4
execute if entity @e[type=minecraft:marker,tag=rpg.bg.throne.5,distance=..8] if items entity @s weapon.* minecraft:enchanted_book[minecraft:custom_data~{pact_tag:1b,pact:5},!minecraft:custom_data~{pact_signed:1b}] run return run function rpg:bossgen/throne/offer_5
execute if entity @e[type=minecraft:marker,tag=rpg.bg.throne.6,distance=..8] if items entity @s weapon.* minecraft:enchanted_book[minecraft:custom_data~{pact_tag:1b,pact:6},!minecraft:custom_data~{pact_signed:1b}] run return run function rpg:bossgen/throne/offer_6
execute if entity @e[type=minecraft:marker,tag=rpg.bg.throne.7,distance=..8] if items entity @s weapon.* minecraft:enchanted_book[minecraft:custom_data~{pact_tag:1b,pact:7},!minecraft:custom_data~{pact_signed:1b}] run return run function rpg:bossgen/throne/offer_7
tellraw @s ["",{"text":"〖罪之王座〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  需献上与这座王座同柱的未立约契约书。","color":"#9C9A94","bold":false,"italic":false}]
