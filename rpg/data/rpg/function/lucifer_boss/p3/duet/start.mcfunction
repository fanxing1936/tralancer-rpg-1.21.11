execute if score #ult rpg_lub matches 1 run tag @s add rpg.lub.u1
execute if score #ult rpg_lub matches 2 run tag @s add rpg.lub.u2
execute if score #ult rpg_lub matches 3 run tag @s add rpg.lub.u3
scoreboard players set @s rpg_lub_c 0
scoreboard players set @s rpg_lub_st 1
scoreboard players set @s rpg_lub_sk 35
scoreboard players set @s rpg_lub_t 0
scoreboard players set #m3_cancel rpg_lub 0
scoreboard players add #duet_n rpg_lub 1
scoreboard players add #duet_rot rpg_lub 1
execute if score #duet_rot rpg_lub matches 4.. run scoreboard players set #duet_rot rpg_lub 1
data merge entity @s {NoAI:1b}
function rpg:lucifer_boss/vo/l14
execute if score #duet_rot rpg_lub matches 1 run scoreboard players set #duet_a rpg_lub 2
execute if score #duet_rot rpg_lub matches 1 run scoreboard players set #duet_b rpg_lub 5
execute if score #duet_rot rpg_lub matches 1 run function rpg:lufinal/pillars/duet {a:2,b:5}
execute if score #duet_rot rpg_lub matches 2 run scoreboard players set #duet_a rpg_lub 3
execute if score #duet_rot rpg_lub matches 2 run scoreboard players set #duet_b rpg_lub 4
execute if score #duet_rot rpg_lub matches 2 run function rpg:lufinal/pillars/duet {a:3,b:4}
execute if score #duet_rot rpg_lub matches 3 run scoreboard players set #duet_a rpg_lub 6
execute if score #duet_rot rpg_lub matches 3 run scoreboard players set #duet_b rpg_lub 7
execute if score #duet_rot rpg_lub matches 3 run function rpg:lufinal/pillars/duet {a:6,b:7}
scoreboard players set #duet_m3 rpg_lub 0
execute if score #m3_done rpg_lub matches 0 if score #duet_n rpg_lub matches 3 run scoreboard players set #duet_m3 rpg_lub 1
execute if score #m3_done rpg_lub matches 0 if score #ult rpg_lub matches 3 run scoreboard players set #duet_m3 rpg_lub 1
