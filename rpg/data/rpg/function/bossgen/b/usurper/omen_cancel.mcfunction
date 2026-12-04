execute at @e[type=minecraft:marker,tag=rpg.bg.drop.usurper,limit=1] run function rpg:bossgen/b/usurper/omen_cancel_fx
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.usurper,limit=1] run kill @e[tag=rpg.bg.fx,distance=..64]
kill @e[type=minecraft:marker,tag=rpg.bg.drop.usurper]
execute as @a if score @s rpg_bg_id = #h_usurper rpg_bg if score #item_usurper rpg_bg matches 0 run function rpg:bossgen/b/usurper/half_cd
execute as @a if score @s rpg_bg_id = #h_usurper rpg_bg run tellraw @s ["",{"text":"〖篡夺者〗","color":"#C9A646","bold":true,"italic":false},{"text":"  你走远了，预兆散去。","color":"#9C9A94","bold":false,"italic":false}]
scoreboard players set #st_usurper rpg_bg 0
scoreboard players set #h_usurper rpg_bg 0
