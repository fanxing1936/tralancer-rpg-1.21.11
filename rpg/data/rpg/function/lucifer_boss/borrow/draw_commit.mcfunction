scoreboard players operation #last_lord rpg_lub = #pick_lord rpg_lub
execute if score #pick_lord rpg_lub matches 2 run scoreboard players remove #bag rpg_lub 4
execute if score #pick_lord rpg_lub matches 3 run scoreboard players remove #bag rpg_lub 8
execute if score #pick_lord rpg_lub matches 4 run scoreboard players remove #bag rpg_lub 16
execute if score #pick_lord rpg_lub matches 5 run scoreboard players remove #bag rpg_lub 32
execute if score #pick_lord rpg_lub matches 6 run scoreboard players remove #bag rpg_lub 64
execute if score #pick_lord rpg_lub matches 7 run scoreboard players remove #bag rpg_lub 128
execute if score #bag rpg_lub matches ..0 run scoreboard players set #bag rpg_lub 252
