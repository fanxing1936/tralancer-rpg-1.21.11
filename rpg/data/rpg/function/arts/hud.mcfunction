data modify storage rpg:arts hud set value []
execute if score @s rpg_art_cls matches 1 run data modify storage rpg:arts hud append value {text:"",italic:0b,extra:[{text:"",font:"rpg:arts_hud",color:"#FFFFFF",bold:0b,italic:0b},{text:" 长剑  ",color:"#C9A646",bold:1b}]}
execute if score @s rpg_art_cls matches 2 run data modify storage rpg:arts hud append value {text:"",italic:0b,extra:[{text:"",font:"rpg:arts_hud",color:"#FFFFFF",bold:0b,italic:0b},{text:" 短刀  ",color:"#C9A646",bold:1b}]}
execute if score @s rpg_art_cls matches 3 run data modify storage rpg:arts hud append value {text:"",italic:0b,extra:[{text:"",font:"rpg:arts_hud",color:"#FFFFFF",bold:0b,italic:0b},{text:" 战斧  ",color:"#C9A646",bold:1b}]}
execute if score @s rpg_art_cls matches 4 run data modify storage rpg:arts hud append value {text:"",italic:0b,extra:[{text:"",font:"rpg:arts_hud",color:"#FFFFFF",bold:0b,italic:0b},{text:" 重锤  ",color:"#C9A646",bold:1b}]}
execute if score @s rpg_art_cls matches 5 run data modify storage rpg:arts hud append value {text:"",italic:0b,extra:[{text:"",font:"rpg:arts_hud",color:"#FFFFFF",bold:0b,italic:0b},{text:" 长枪  ",color:"#C9A646",bold:1b}]}
execute if score @s rpg_art_cls matches 6 run data modify storage rpg:arts hud append value {text:"",italic:0b,extra:[{text:"",font:"rpg:arts_hud",color:"#FFFFFF",bold:0b,italic:0b},{text:" 长弓  ",color:"#C9A646",bold:1b}]}
execute if score @s rpg_art_cls matches 7 run data modify storage rpg:arts hud append value {text:"",italic:0b,extra:[{text:"",font:"rpg:arts_hud",color:"#FFFFFF",bold:0b,italic:0b},{text:" 劲弩  ",color:"#C9A646",bold:1b}]}
execute if score @s rpg_art_cls matches 1 run scoreboard players operation @s rpg_art_s1 = @s rpg_ac11
execute if score @s rpg_art_cls matches 1 run scoreboard players operation @s rpg_art_s2 = @s rpg_ac12
execute if score @s rpg_art_cls matches 1 run scoreboard players operation @s rpg_art_s3 = @s rpg_ac13
execute if score @s rpg_art_cls matches 1 run scoreboard players operation @s rpg_art_s4 = @s rpg_ac14
execute if score @s rpg_art_cls matches 1 run scoreboard players operation @s rpg_art_s5 = @s rpg_ac15
execute if score @s rpg_art_cls matches 2 run scoreboard players operation @s rpg_art_s1 = @s rpg_ac21
execute if score @s rpg_art_cls matches 2 run scoreboard players operation @s rpg_art_s2 = @s rpg_ac22
execute if score @s rpg_art_cls matches 2 run scoreboard players operation @s rpg_art_s3 = @s rpg_ac23
execute if score @s rpg_art_cls matches 2 run scoreboard players operation @s rpg_art_s4 = @s rpg_ac24
execute if score @s rpg_art_cls matches 2 run scoreboard players operation @s rpg_art_s5 = @s rpg_ac25
execute if score @s rpg_art_cls matches 3 run scoreboard players operation @s rpg_art_s1 = @s rpg_ac31
execute if score @s rpg_art_cls matches 3 run scoreboard players operation @s rpg_art_s2 = @s rpg_ac32
execute if score @s rpg_art_cls matches 3 run scoreboard players operation @s rpg_art_s3 = @s rpg_ac33
execute if score @s rpg_art_cls matches 3 run scoreboard players operation @s rpg_art_s4 = @s rpg_ac34
execute if score @s rpg_art_cls matches 3 run scoreboard players operation @s rpg_art_s5 = @s rpg_ac35
execute if score @s rpg_art_cls matches 4 run scoreboard players operation @s rpg_art_s1 = @s rpg_ac41
execute if score @s rpg_art_cls matches 4 run scoreboard players operation @s rpg_art_s2 = @s rpg_ac42
execute if score @s rpg_art_cls matches 4 run scoreboard players operation @s rpg_art_s3 = @s rpg_ac43
execute if score @s rpg_art_cls matches 4 run scoreboard players operation @s rpg_art_s4 = @s rpg_ac44
execute if score @s rpg_art_cls matches 4 run scoreboard players operation @s rpg_art_s5 = @s rpg_ac45
execute if score @s rpg_art_cls matches 5 run scoreboard players operation @s rpg_art_s1 = @s rpg_ac51
execute if score @s rpg_art_cls matches 5 run scoreboard players operation @s rpg_art_s2 = @s rpg_ac52
execute if score @s rpg_art_cls matches 5 run scoreboard players operation @s rpg_art_s3 = @s rpg_ac53
execute if score @s rpg_art_cls matches 5 run scoreboard players operation @s rpg_art_s4 = @s rpg_ac54
execute if score @s rpg_art_cls matches 5 run scoreboard players operation @s rpg_art_s5 = @s rpg_ac55
execute if score @s rpg_art_cls matches 6 run scoreboard players operation @s rpg_art_s1 = @s rpg_ac61
execute if score @s rpg_art_cls matches 6 run scoreboard players operation @s rpg_art_s2 = @s rpg_ac62
execute if score @s rpg_art_cls matches 6 run scoreboard players operation @s rpg_art_s3 = @s rpg_ac63
execute if score @s rpg_art_cls matches 6 run scoreboard players operation @s rpg_art_s4 = @s rpg_ac64
execute if score @s rpg_art_cls matches 6 run scoreboard players operation @s rpg_art_s5 = @s rpg_ac65
execute if score @s rpg_art_cls matches 7 run scoreboard players operation @s rpg_art_s1 = @s rpg_ac71
execute if score @s rpg_art_cls matches 7 run scoreboard players operation @s rpg_art_s2 = @s rpg_ac72
execute if score @s rpg_art_cls matches 7 run scoreboard players operation @s rpg_art_s3 = @s rpg_ac73
execute if score @s rpg_art_cls matches 7 run scoreboard players operation @s rpg_art_s4 = @s rpg_ac74
execute if score @s rpg_art_cls matches 7 run scoreboard players operation @s rpg_art_s5 = @s rpg_ac75
scoreboard players operation @s rpg_art_s1 -= #now rpg_art
scoreboard players add @s rpg_art_s1 19
scoreboard players operation @s rpg_art_s1 /= #20 rpg_art
execute if score @s rpg_art_cls matches 1..7 run function rpg:arts/hud/lk1
scoreboard players operation @s rpg_art_s2 -= #now rpg_art
scoreboard players add @s rpg_art_s2 19
scoreboard players operation @s rpg_art_s2 /= #20 rpg_art
execute if score @s rpg_art_cls matches 1..7 run function rpg:arts/hud/lk2
scoreboard players operation @s rpg_art_s3 -= #now rpg_art
scoreboard players add @s rpg_art_s3 19
scoreboard players operation @s rpg_art_s3 /= #20 rpg_art
execute if score @s rpg_art_cls matches 1..7 run function rpg:arts/hud/lk3
scoreboard players operation @s rpg_art_s4 -= #now rpg_art
scoreboard players add @s rpg_art_s4 19
scoreboard players operation @s rpg_art_s4 /= #20 rpg_art
execute if score @s rpg_art_cls matches 1..7 run function rpg:arts/hud/lk4
scoreboard players operation @s rpg_art_s5 -= #now rpg_art
scoreboard players add @s rpg_art_s5 19
scoreboard players operation @s rpg_art_s5 /= #20 rpg_art
execute if score @s rpg_art_cls matches 1..7 run function rpg:arts/hud/lk5
scoreboard players operation @s rpg_art_s6 = @s rpg_art_hi
scoreboard players operation @s rpg_art_s6 -= #now rpg_art
scoreboard players add @s rpg_art_s6 19
scoreboard players operation @s rpg_art_s6 /= #20 rpg_art
execute if score @s rpg_art_s6 matches 1.. run data modify storage rpg:arts hud append value {text:" ",color:"#9C9A94",italic:0b,extra:[{text:"",font:"rpg:arts_hud",color:"#6A6A6A",bold:0b,italic:0b},{text:"高阶 "},{score:{name:"@s",objective:"rpg_art_s6"}}]}
execute unless score @s rpg_art_s6 matches 1.. run data modify storage rpg:arts hud append value {text:" ",color:"#70DB70",italic:0b,extra:[{text:"",font:"rpg:arts_hud",color:"#FFFFFF",bold:0b,italic:0b},{text:"高阶"}]}
scoreboard players operation @s rpg_art_s7 = @s rpg_art_sw
scoreboard players operation @s rpg_art_s7 -= #now rpg_art
scoreboard players add @s rpg_art_s7 19
scoreboard players operation @s rpg_art_s7 /= #20 rpg_art
execute if score @s rpg_art_cl2 matches 1.. if score @s rpg_art_s7 matches 1.. run data modify storage rpg:arts hud append value {text:"  ",color:"#9C9A94",italic:0b,extra:[{text:"",font:"rpg:arts_hud",color:"#6A6A6A",bold:0b,italic:0b},{text:"切手 "},{score:{name:"@s",objective:"rpg_art_s7"}}]}
execute if score @s rpg_art_cl2 matches 1.. unless score @s rpg_art_s7 matches 1.. run data modify storage rpg:arts hud append value {text:"  ",color:"#70DB70",italic:0b,extra:[{text:"",font:"rpg:arts_hud",color:"#FFFFFF",bold:0b,italic:0b},{text:"切手"}]}
execute if score @s rpg_art_ht >= #now rpg_art run function rpg:arts/hud/flash
title @s actionbar {storage:"rpg:arts",nbt:"hud[]",interpret:true,separator:""}
