execute at @e[type=minecraft:marker,tag=rpg.bg.drop.pope,limit=1] run function rpg:bossgen/b/pope/omen_cancel_fx
execute at @e[type=minecraft:marker,tag=rpg.bg.drop.pope,limit=1] run kill @e[tag=rpg.bg.fx,distance=..64]
kill @e[type=minecraft:marker,tag=rpg.bg.drop.pope]
execute as @a if score @s rpg_bg_id = #h_pope rpg_bg if score #item_pope rpg_bg matches 0 run function rpg:bossgen/b/pope/half_cd
execute as @a if score @s rpg_bg_id = #h_pope rpg_bg run tellraw @s ["",{"text":"〖教廷〗","color":"#C9A646","bold":true,"italic":false},{"text":"  你走远了，预兆散去。","color":"#9C9A94","bold":false,"italic":false}]
scoreboard players set #st_pope rpg_bg 0
scoreboard players set #h_pope rpg_bg 0
