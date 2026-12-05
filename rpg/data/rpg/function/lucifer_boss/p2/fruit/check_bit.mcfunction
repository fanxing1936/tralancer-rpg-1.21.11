scoreboard players set #has_bit rpg_lub 0
execute if score #cand rpg_lub matches 2 run scoreboard players operation #t rpg_lub = #fbag rpg_lub
execute if score #cand rpg_lub matches 2 run scoreboard players set #k rpg_lub 4
execute if score #cand rpg_lub matches 2 run scoreboard players operation #t rpg_lub /= #k rpg_lub
execute if score #cand rpg_lub matches 2 run scoreboard players set #k rpg_lub 2
execute if score #cand rpg_lub matches 2 run scoreboard players operation #t rpg_lub %= #k rpg_lub
execute if score #cand rpg_lub matches 2 if score #t rpg_lub matches 1 run scoreboard players set #has_bit rpg_lub 1
execute if score #cand rpg_lub matches 3 run scoreboard players operation #t rpg_lub = #fbag rpg_lub
execute if score #cand rpg_lub matches 3 run scoreboard players set #k rpg_lub 8
execute if score #cand rpg_lub matches 3 run scoreboard players operation #t rpg_lub /= #k rpg_lub
execute if score #cand rpg_lub matches 3 run scoreboard players set #k rpg_lub 2
execute if score #cand rpg_lub matches 3 run scoreboard players operation #t rpg_lub %= #k rpg_lub
execute if score #cand rpg_lub matches 3 if score #t rpg_lub matches 1 run scoreboard players set #has_bit rpg_lub 1
execute if score #cand rpg_lub matches 4 run scoreboard players operation #t rpg_lub = #fbag rpg_lub
execute if score #cand rpg_lub matches 4 run scoreboard players set #k rpg_lub 16
execute if score #cand rpg_lub matches 4 run scoreboard players operation #t rpg_lub /= #k rpg_lub
execute if score #cand rpg_lub matches 4 run scoreboard players set #k rpg_lub 2
execute if score #cand rpg_lub matches 4 run scoreboard players operation #t rpg_lub %= #k rpg_lub
execute if score #cand rpg_lub matches 4 if score #t rpg_lub matches 1 run scoreboard players set #has_bit rpg_lub 1
execute if score #cand rpg_lub matches 5 run scoreboard players operation #t rpg_lub = #fbag rpg_lub
execute if score #cand rpg_lub matches 5 run scoreboard players set #k rpg_lub 32
execute if score #cand rpg_lub matches 5 run scoreboard players operation #t rpg_lub /= #k rpg_lub
execute if score #cand rpg_lub matches 5 run scoreboard players set #k rpg_lub 2
execute if score #cand rpg_lub matches 5 run scoreboard players operation #t rpg_lub %= #k rpg_lub
execute if score #cand rpg_lub matches 5 if score #t rpg_lub matches 1 run scoreboard players set #has_bit rpg_lub 1
execute if score #cand rpg_lub matches 6 run scoreboard players operation #t rpg_lub = #fbag rpg_lub
execute if score #cand rpg_lub matches 6 run scoreboard players set #k rpg_lub 64
execute if score #cand rpg_lub matches 6 run scoreboard players operation #t rpg_lub /= #k rpg_lub
execute if score #cand rpg_lub matches 6 run scoreboard players set #k rpg_lub 2
execute if score #cand rpg_lub matches 6 run scoreboard players operation #t rpg_lub %= #k rpg_lub
execute if score #cand rpg_lub matches 6 if score #t rpg_lub matches 1 run scoreboard players set #has_bit rpg_lub 1
execute if score #cand rpg_lub matches 7 run scoreboard players operation #t rpg_lub = #fbag rpg_lub
execute if score #cand rpg_lub matches 7 run scoreboard players set #k rpg_lub 128
execute if score #cand rpg_lub matches 7 run scoreboard players operation #t rpg_lub /= #k rpg_lub
execute if score #cand rpg_lub matches 7 run scoreboard players set #k rpg_lub 2
execute if score #cand rpg_lub matches 7 run scoreboard players operation #t rpg_lub %= #k rpg_lub
execute if score #cand rpg_lub matches 7 if score #t rpg_lub matches 1 run scoreboard players set #has_bit rpg_lub 1
