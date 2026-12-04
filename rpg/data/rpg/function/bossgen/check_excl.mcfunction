scoreboard players set #ok rpg_bg 1
execute unless dimension minecraft:overworld run return run scoreboard players set #ok rpg_bg 0
execute unless score @s rpg_ob matches 100 run return run scoreboard players set #ok rpg_bg 0
execute if entity @s[gamemode=spectator] run return run scoreboard players set #ok rpg_bg 0
execute if score #chk_lair rpg_bg matches 0 positioned 0 ~ 0 if entity @s[distance=..128] run return run scoreboard players set #ok rpg_bg 0
execute if entity @e[type=minecraft:marker,tag=rpg.slb.center,distance=..64] run return run scoreboard players set #ok rpg_bg 0
execute if entity @e[type=minecraft:marker,tag=rpg.jqb.center,distance=..64] run return run scoreboard players set #ok rpg_bg 0
execute if entity @e[type=minecraft:marker,tag=rpg.pf.center,distance=..64] run return run scoreboard players set #ok rpg_bg 0
execute if entity @e[type=minecraft:marker,tag=rpg.usb.center,distance=..64] run return run scoreboard players set #ok rpg_bg 0
execute if entity @e[type=minecraft:marker,tag=rpg.mkb.center,distance=..64] run return run scoreboard players set #ok rpg_bg 0
execute if entity @e[type=minecraft:marker,tag=rpg.lub.center,distance=..64] run return run scoreboard players set #ok rpg_bg 0
execute if score #chk_lair rpg_bg matches 0 if entity @e[type=minecraft:marker,tag=rpg.tw.c,scores={rpg_tw_id=1..20},distance=..112] run return run scoreboard players set #ok rpg_bg 0
execute if score #chk_item rpg_bg matches 0 if score #active_nat rpg_bg matches 2.. run return run scoreboard players set #ok rpg_bg 0
scoreboard players operation #min_tier rpg_bg = #chk_rec rpg_bg
scoreboard players remove #min_tier rpg_bg 2
execute if score #min_tier rpg_bg matches ..0 run scoreboard players set #min_tier rpg_bg 1
scoreboard players add @s rpg_sef 0
execute if score #chk_item rpg_bg matches 0 if score @s rpg_sef < #min_tier rpg_bg run return run scoreboard players set #ok rpg_bg 0
