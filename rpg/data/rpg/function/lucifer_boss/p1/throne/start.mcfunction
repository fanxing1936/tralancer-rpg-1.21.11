function rpg:lucifer_fight/cancel
tag @s add rpg.lub.throne_done
tag @s add rpg.lub.throne
scoreboard players set @s rpg_l2_st 3
scoreboard players set @s rpg_l2_t 0
scoreboard players set @s rpg_l2_sk 21
function rpg:lucifer_fight/hold
scoreboard players set @s rpg_dm_cd 60
function rpg:lufinal/fx/throne/rise
function rpg:lufinal/vo/say {id:"L03"}
# 同时点亮两根不重复的罪柱，连放两招普通技能
function rpg:lucifer_boss/borrow/draw
scoreboard players operation #th_l1 rpg_lub = #pick_lord rpg_lub
function rpg:lucifer_boss/borrow/warn_p1
function rpg:lucifer_boss/borrow/draw
scoreboard players operation #th_l2 rpg_lub = #pick_lord rpg_lub
function rpg:lucifer_boss/borrow/warn_p1
