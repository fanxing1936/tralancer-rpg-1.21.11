scoreboard players set #vd_throne rpg_bg 0
execute if entity @s[tag=rpg.bg.throne_lord] run scoreboard players set #vd_throne rpg_bg 1
execute if score @s rpg_dm_lord matches 1 as @a[tag=rpg.bg.vp] run function rpg:bossgen/verdict/seal_1
execute if score @s rpg_dm_lord matches 2 as @a[tag=rpg.bg.vp] run function rpg:bossgen/verdict/seal_2
execute if score @s rpg_dm_lord matches 3 as @a[tag=rpg.bg.vp] run function rpg:bossgen/verdict/seal_3
execute if score @s rpg_dm_lord matches 4 as @a[tag=rpg.bg.vp] run function rpg:bossgen/verdict/seal_4
execute if score @s rpg_dm_lord matches 5 as @a[tag=rpg.bg.vp] run function rpg:bossgen/verdict/seal_5
execute if score @s rpg_dm_lord matches 6 as @a[tag=rpg.bg.vp] run function rpg:bossgen/verdict/seal_6
execute if score @s rpg_dm_lord matches 7 as @a[tag=rpg.bg.vp] run function rpg:bossgen/verdict/seal_7
tag @a remove rpg.bg.vp
