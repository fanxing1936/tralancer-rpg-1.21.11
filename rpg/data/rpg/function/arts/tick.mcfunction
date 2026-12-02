execute store result score #now rpg_art run time query gametime
scoreboard players operation #t4 rpg_art = #now rpg_art
scoreboard players set #4 rpg_art 4
scoreboard players operation #t4 rpg_art %= #4 rpg_art
scoreboard players operation #t20 rpg_art = #now rpg_art
scoreboard players operation #t20 rpg_art %= #20 rpg_art
scoreboard players operation #t10 rpg_art = #now rpg_art
scoreboard players operation #t10 rpg_art %= #10 rpg_art
execute as @a at @s run function rpg:arts/player
execute if score #zones rpg_art matches 1 run function rpg:arts/zones
execute as @e[type=minecraft:text_display,tag=rpg.art.fx] at @s run function rpg:arts/fx/tick
execute as @e[type=minecraft:item_display,tag=rpg.art.fx] at @s run function rpg:arts/fx/tick
execute if score #t4 rpg_art matches 0 as @e[type=minecraft:item] if items entity @s contents *[minecraft:custom_data~{rpg_art:{}}] run kill @s
execute as @a[scores={rpg_art_do=1..}] at @s run function rpg:arts/press
execute if score #t20 rpg_art matches 0 run scoreboard players enable @a rpg_art_do
execute if score #t20 rpg_art matches 0 run tag @e[tag=rpg.art.stun] remove rpg.art.stun
execute if score #t20 rpg_art matches 0 run function rpg:arts/sweeps
