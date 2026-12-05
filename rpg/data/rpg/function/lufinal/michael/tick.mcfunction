# 米迦勒虚影在场时每刻（as/at 他）：落下 20 刻 → 出手 → 再留 60 刻 → 收翼消散
scoreboard players add #mi rpg_lufinal 1
execute if score #mi rpg_lufinal matches 1..20 run tp @s ~ ~-0.3 ~
execute if score #mi rpg_lufinal matches 22 if score #min rpg_lufinal matches 1 run function rpg:lufinal/michael/hit/1
execute if score #mi rpg_lufinal matches 22 if score #min rpg_lufinal matches 2 run function rpg:lufinal/michael/hit/2
execute if score #mi rpg_lufinal matches 22 if score #min rpg_lufinal matches 3 run function rpg:lufinal/michael/hit/3
execute if score #mi rpg_lufinal matches 22 if score #min rpg_lufinal matches 4 run function rpg:lufinal/michael/hit/4
particle minecraft:dust{color:[1.00,0.85,0.35],scale:1.2} ~ ~2 ~ 0.5 1.2 0.5 0 2 force @a[distance=..96]
execute if score #mi rpg_lufinal matches 82.. run function rpg:lufinal/michael/leave
