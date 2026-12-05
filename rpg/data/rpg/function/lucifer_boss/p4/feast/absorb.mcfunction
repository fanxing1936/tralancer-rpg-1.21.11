execute store result score #mcnt rpg_lub if entity @e[tag=rpg.lub.mite]
execute if score #mcnt rpg_lub matches ..0 run return 0
scoreboard players set #k rpg_lub 150
scoreboard players operation #mcnt rpg_lub *= #k rpg_lub
execute store result score #h rpg_lub run data get entity @s Health 10
scoreboard players operation #h rpg_lub += #mcnt rpg_lub
execute if score #h rpg_lub matches 10000.. run scoreboard players set #h rpg_lub 10000
execute store result entity @s Health float 0.1 run scoreboard players get #h rpg_lub
execute as @e[tag=rpg.lub.mite] run tp @s ~ -256 ~
kill @e[tag=rpg.lub.mite]
function rpg:lucifer_boss/read_hp
