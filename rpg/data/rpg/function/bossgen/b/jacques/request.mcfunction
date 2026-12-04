scoreboard players set #req_ok rpg_bg 0
scoreboard players operation #chk_lair rpg_bg = #req_lair rpg_bg
scoreboard players operation #chk_item rpg_bg = #req_item rpg_bg
scoreboard players set #chk_rec rpg_bg 5
function rpg:bossgen/check_excl
execute if score #ok rpg_bg matches 0 run return 0
execute if score #cd_jacques rpg_bg > #now rpg_bg run return run function rpg:bossgen/b/jacques/msg_cd
scoreboard players add @s rpg_bg_cd_jacques 0
execute if score @s rpg_bg_cd_jacques > #now rpg_bg run return run function rpg:bossgen/b/jacques/msg_pcd
scoreboard players set #busy rpg_bg 0
execute if score #fight rpg_jq matches 1 run scoreboard players set #busy rpg_bg 1
execute if score #st_jacques rpg_bg matches 1..4 run scoreboard players set #busy rpg_bg 1
execute if score #busy rpg_bg matches 1 run return run function rpg:bossgen/b/jacques/enqueue
scoreboard players set #req_ok rpg_bg 1
scoreboard players operation #h_jacques rpg_bg = @s rpg_bg_id
scoreboard players operation #via_jacques rpg_bg = #req_via rpg_bg
scoreboard players operation #lair_jacques rpg_bg = #req_lair rpg_bg
scoreboard players operation #item_jacques rpg_bg = #req_item rpg_bg
scoreboard players operation #fxn_jacques rpg_bg = #req_fxn rpg_bg
scoreboard players set #req_fxn rpg_bg 0
scoreboard players set #retry_jacques rpg_bg 0
execute if score #req_at_mark rpg_bg matches 1 run return run function rpg:bossgen/b/jacques/omen_from_mark
function rpg:bossgen/b/jacques/try_place
