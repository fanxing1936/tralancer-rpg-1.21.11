scoreboard players set @s rpg_l2_st 3
scoreboard players set @s rpg_l2_t 0
scoreboard players set @s rpg_l2_sk 20
function rpg:lucifer_fight/hold
scoreboard players set @s rpg_dm_cd 50
scoreboard players set @s rpg_lub_b 0
function rpg:lucifer_boss/borrow/draw
scoreboard players operation #b1_lord rpg_lub = #pick_lord rpg_lub
function rpg:lucifer_boss/borrow/warn_p1
function rpg:lucifer_boss/vo/l02
