kill @e[tag=rpg.lub.fruit_hit]
kill @e[type=minecraft:marker,tag=rpg.lub.fdrop]
scoreboard players set #borrow_pct rpg_lub 50
scoreboard players set #cand rpg_lub 2
function rpg:lucifer_boss/p2/fruit/check_bit
execute if score #ripe_lord rpg_lub matches 2 run scoreboard players set #has_bit rpg_lub 1
execute if score #has_bit rpg_lub matches 1 at @s positioned ~6 ~ ~0 run function rpg:lucifer_boss/p2/fruit/drop_half_2
scoreboard players set #cand rpg_lub 3
function rpg:lucifer_boss/p2/fruit/check_bit
execute if score #ripe_lord rpg_lub matches 3 run scoreboard players set #has_bit rpg_lub 1
execute if score #has_bit rpg_lub matches 1 at @s positioned ~-6 ~ ~0 run function rpg:lucifer_boss/p2/fruit/drop_half_3
scoreboard players set #cand rpg_lub 4
function rpg:lucifer_boss/p2/fruit/check_bit
execute if score #ripe_lord rpg_lub matches 4 run scoreboard players set #has_bit rpg_lub 1
execute if score #has_bit rpg_lub matches 1 at @s positioned ~0 ~ ~6 run function rpg:lucifer_boss/p2/fruit/drop_half_4
scoreboard players set #cand rpg_lub 5
function rpg:lucifer_boss/p2/fruit/check_bit
execute if score #ripe_lord rpg_lub matches 5 run scoreboard players set #has_bit rpg_lub 1
execute if score #has_bit rpg_lub matches 1 at @s positioned ~0 ~ ~-6 run function rpg:lucifer_boss/p2/fruit/drop_half_5
scoreboard players set #cand rpg_lub 6
function rpg:lucifer_boss/p2/fruit/check_bit
execute if score #ripe_lord rpg_lub matches 6 run scoreboard players set #has_bit rpg_lub 1
execute if score #has_bit rpg_lub matches 1 at @s positioned ~5 ~ ~5 run function rpg:lucifer_boss/p2/fruit/drop_half_6
scoreboard players set #cand rpg_lub 7
function rpg:lucifer_boss/p2/fruit/check_bit
execute if score #ripe_lord rpg_lub matches 7 run scoreboard players set #has_bit rpg_lub 1
execute if score #has_bit rpg_lub matches 1 at @s positioned ~-5 ~ ~-5 run function rpg:lucifer_boss/p2/fruit/drop_half_7
scoreboard players set #borrow_pct rpg_lub 0
scoreboard players set #ripe_lord rpg_lub 0
scoreboard players set #ripe_t rpg_lub 0
scoreboard players set #fruit_t rpg_lub 500
function rpg:lucifer_boss/p2/fruit/regrow
