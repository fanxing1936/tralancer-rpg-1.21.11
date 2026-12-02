scoreboard players set #lk rpg_art 0
execute if score #lk rpg_art matches 1 run return run data modify storage rpg:arts hud append value {text:"1· ",color:"#5A5852",italic:0b}
execute if score @s rpg_art_s1 matches 1.. run return run function rpg:arts/hud/cd1
data modify storage rpg:arts hud append value {text:"1 ",color:"#FFD85A",bold:1b,italic:0b}
