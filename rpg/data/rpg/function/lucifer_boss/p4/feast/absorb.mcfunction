execute store result score #mcnt rpg_lub if entity @e[tag=rpg.lub.mite]
execute if score #mcnt rpg_lub matches ..0 run return 0
scoreboard players set #k rpg_lub 150
scoreboard players operation #mcnt rpg_lub *= #k rpg_lub
# 回血加进虚拟血池（read_hp 每刻把真血补满，加在真血上会被吃掉）
scoreboard players operation @s rpg_lub_v += #mcnt rpg_lub
execute as @e[tag=rpg.lub.mite] run tp @s ~ -256 ~
kill @e[tag=rpg.lub.mite]
function rpg:lucifer_boss/read_hp
