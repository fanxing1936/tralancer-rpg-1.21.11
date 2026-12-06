scoreboard players operation #u rpg_tw = #fx14 rpg_tw
scoreboard players operation #v rpg_tw = #fz14 rpg_tw
scoreboard players operation #v rpg_tw *= #cm1 rpg_tw
function rpg:town/w/sv/pa
scoreboard players operation #pa14 rpg_tw = #pa rpg_tw
scoreboard players operation #t rpg_tw = #fx14 rpg_tw
scoreboard players operation #t rpg_tw *= #fx14 rpg_tw
scoreboard players operation #w rpg_tw = #fz14 rpg_tw
scoreboard players operation #w rpg_tw *= #fz14 rpg_tw
scoreboard players operation #t rpg_tw += #w rpg_tw
scoreboard players set #rg14 rpg_tw 0
execute if score #t rpg_tw matches 6250000.. run scoreboard players set #rg14 rpg_tw 1
execute if score #rg14 rpg_tw matches 0 run scoreboard players add #n0 rpg_tw 1
execute if score #rg14 rpg_tw matches 1 run scoreboard players add #n1 rpg_tw 1
