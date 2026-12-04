execute at @e[type=minecraft:marker,tag=rpg.bg.drop.michael,limit=1] run function rpg:bossgen/b/michael/omen_cancel_fx
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.michael,limit=1] run kill @e[tag=rpg.bg.fx,distance=..64]
kill @e[type=minecraft:marker,tag=rpg.bg.drop.michael]
execute as @a if score @s rpg_bg_id = #h_michael rpg_bg if score #item_michael rpg_bg matches 0 run function rpg:bossgen/b/michael/half_cd
execute as @a if score @s rpg_bg_id = #h_michael rpg_bg run tellraw @s ["",{"text":"〖天使长〗","color":"#C9A646","bold":true,"italic":false},{"text":"  你走远了，预兆散去。","color":"#9C9A94","bold":false,"italic":false}]
execute as @a[tag=rpg.bg.mic_feather] if score @s rpg_bg_id = #h_michael rpg_bg run function rpg:bossgen/michael/return_feather
scoreboard players set #st_michael rpg_bg 0
scoreboard players set #h_michael rpg_bg 0
