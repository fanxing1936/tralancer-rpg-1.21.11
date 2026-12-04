execute at @e[type=minecraft:marker,tag=rpg.bg.drop.saul,limit=1] run function rpg:bossgen/b/saul/omen_cancel_fx
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.saul,limit=1] run kill @e[tag=rpg.bg.fx,distance=..64]
kill @e[type=minecraft:marker,tag=rpg.bg.drop.saul]
execute as @a if score @s rpg_bg_id = #h_saul rpg_bg if score #item_saul rpg_bg matches 0 run function rpg:bossgen/b/saul/half_cd
execute as @a if score @s rpg_bg_id = #h_saul rpg_bg run tellraw @s ["",{"text":"〖扫罗〗","color":"#C9A646","bold":true,"italic":false},{"text":"  你走远了，预兆散去。","color":"#9C9A94","bold":false,"italic":false}]
scoreboard players set #st_saul rpg_bg 0
scoreboard players set #h_saul rpg_bg 0
