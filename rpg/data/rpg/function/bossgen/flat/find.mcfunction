execute store result score #py rpg_bg run data get entity @s Pos[1]
scoreboard players set #fok rpg_bg 0
execute store result score #fdir rpg_bg run random value 0..7
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 0 run function rpg:bossgen/flat/dir_0
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 1 run function rpg:bossgen/flat/dir_1
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 2 run function rpg:bossgen/flat/dir_2
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 3 run function rpg:bossgen/flat/dir_3
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 4 run function rpg:bossgen/flat/dir_4
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 5 run function rpg:bossgen/flat/dir_5
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 6 run function rpg:bossgen/flat/dir_6
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 7 run function rpg:bossgen/flat/dir_7
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 0 run function rpg:bossgen/flat/dir_2
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 1 run function rpg:bossgen/flat/dir_3
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 2 run function rpg:bossgen/flat/dir_4
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 3 run function rpg:bossgen/flat/dir_5
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 4 run function rpg:bossgen/flat/dir_6
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 5 run function rpg:bossgen/flat/dir_7
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 6 run function rpg:bossgen/flat/dir_0
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 7 run function rpg:bossgen/flat/dir_1
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 0 run function rpg:bossgen/flat/dir_4
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 1 run function rpg:bossgen/flat/dir_5
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 2 run function rpg:bossgen/flat/dir_6
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 3 run function rpg:bossgen/flat/dir_7
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 4 run function rpg:bossgen/flat/dir_0
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 5 run function rpg:bossgen/flat/dir_1
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 6 run function rpg:bossgen/flat/dir_2
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 7 run function rpg:bossgen/flat/dir_3
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 0 run function rpg:bossgen/flat/dir_6
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 1 run function rpg:bossgen/flat/dir_7
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 2 run function rpg:bossgen/flat/dir_0
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 3 run function rpg:bossgen/flat/dir_1
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 4 run function rpg:bossgen/flat/dir_2
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 5 run function rpg:bossgen/flat/dir_3
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 6 run function rpg:bossgen/flat/dir_4
execute if score #fok rpg_bg matches 0 if score #fdir rpg_bg matches 7 run function rpg:bossgen/flat/dir_5
