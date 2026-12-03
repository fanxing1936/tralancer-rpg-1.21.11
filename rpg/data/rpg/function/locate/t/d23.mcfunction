# 到 尼古拉城堡 的距离平方（as 玩家，#px/#pz 已存）
scoreboard players operation #dx rpg_loc = #x23 rpg_tw
scoreboard players operation #dx rpg_loc -= #px rpg_loc
scoreboard players operation #dx rpg_loc *= #dx rpg_loc
scoreboard players operation #dz rpg_loc = #z23 rpg_tw
scoreboard players operation #dz rpg_loc -= #pz rpg_loc
scoreboard players operation #dz rpg_loc *= #dz rpg_loc
scoreboard players operation #dx rpg_loc += #dz rpg_loc
execute if score #dx rpg_loc < #best rpg_loc run scoreboard players set #bi rpg_loc 23
execute if score #dx rpg_loc < #best rpg_loc run scoreboard players operation #best rpg_loc = #dx rpg_loc
