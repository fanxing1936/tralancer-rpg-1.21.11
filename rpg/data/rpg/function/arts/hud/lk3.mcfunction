scoreboard players set #lk rpg_art 0
execute if score @s rpg_art_cls matches 1 unless score @s rpg_au1 matches 2.. run scoreboard players set #lk rpg_art 1
execute if score @s rpg_art_cls matches 2 unless score @s rpg_au2 matches 2.. run scoreboard players set #lk rpg_art 1
execute if score @s rpg_art_cls matches 3 unless score @s rpg_au3 matches 2.. run scoreboard players set #lk rpg_art 1
execute if score @s rpg_art_cls matches 4 unless score @s rpg_au4 matches 2.. run scoreboard players set #lk rpg_art 1
execute if score @s rpg_art_cls matches 5 unless score @s rpg_au5 matches 2.. run scoreboard players set #lk rpg_art 1
execute if score @s rpg_art_cls matches 6 unless score @s rpg_au6 matches 2.. run scoreboard players set #lk rpg_art 1
execute if score @s rpg_art_cls matches 7 unless score @s rpg_au7 matches 2.. run scoreboard players set #lk rpg_art 1
execute if score #lk rpg_art matches 1 run return run data modify storage rpg:arts hud append value {text:"",italic:0b,extra:[{text:"",font:"rpg:arts_hud",color:"#FFFFFF",bold:0b,italic:0b},{text:" "}]}
execute if score @s rpg_art_s3 matches 1.. run return run function rpg:arts/hud/cd3
data modify storage rpg:arts hud append value {text:"",italic:0b,extra:[{text:"",font:"rpg:arts_hud",color:"#FFFFFF",bold:0b,italic:0b},{text:" "}]}
