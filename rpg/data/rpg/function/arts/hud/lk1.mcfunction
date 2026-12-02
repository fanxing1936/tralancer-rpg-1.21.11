scoreboard players set #lk rpg_art 0
execute if score #lk rpg_art matches 1 run return run data modify storage rpg:arts hud append value {text:"",italic:0b,extra:[{text:"",font:"rpg:arts_hud",color:"#FFFFFF",bold:0b,italic:0b},{text:" "}]}
execute if score @s rpg_art_s1 matches 1.. run return run function rpg:arts/hud/cd1
data modify storage rpg:arts hud append value {text:"",italic:0b,extra:[{text:"",font:"rpg:arts_hud",color:"#FFFFFF",bold:0b,italic:0b},{text:" "}]}
