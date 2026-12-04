function rpg:inquest/seal/reindex
data modify storage rpg:panel ui set value {title:{text:""},body:[],actions:[]}
scoreboard players add @s rpg_agit 0
execute store result storage rpg:panel v.rpg_agit int 1 run scoreboard players get @s rpg_agit
scoreboard players add @s rpg_case1 0
execute store result storage rpg:panel v.rpg_case1 int 1 run scoreboard players get @s rpg_case1
scoreboard players add @s rpg_case2 0
execute store result storage rpg:panel v.rpg_case2 int 1 run scoreboard players get @s rpg_case2
scoreboard players add @s rpg_case3 0
execute store result storage rpg:panel v.rpg_case3 int 1 run scoreboard players get @s rpg_case3
scoreboard players add @s rpg_case4 0
execute store result storage rpg:panel v.rpg_case4 int 1 run scoreboard players get @s rpg_case4
scoreboard players add @s rpg_case5 0
execute store result storage rpg:panel v.rpg_case5 int 1 run scoreboard players get @s rpg_case5
scoreboard players add @s rpg_case6 0
execute store result storage rpg:panel v.rpg_case6 int 1 run scoreboard players get @s rpg_case6
scoreboard players add @s rpg_case7 0
execute store result storage rpg:panel v.rpg_case7 int 1 run scoreboard players get @s rpg_case7
scoreboard players add @s rpg_bg_exc 0
scoreboard players add @s rpg_bg_slc 0
execute store result storage rpg:panel v.bg_exc int 1 run scoreboard players get @s rpg_bg_exc
execute store result storage rpg:panel v.bg_slc int 1 run scoreboard players get @s rpg_bg_slc
function rpg:panel/pages/panel_inquest with storage rpg:panel v
data modify storage rpg:panel ui.tab set value 4
function rpg:panel/ui/show with storage rpg:panel ui
