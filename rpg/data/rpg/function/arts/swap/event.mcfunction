execute if predicate rpg:forge/sneaking run return run function rpg:arts/exit
execute unless score @s rpg_art_cl2 matches 1.. run return run function rpg:arts/mirror/all
function rpg:arts/sync
execute store result storage rpg:arts tmp.id int 1 run scoreboard players get @s rpg_fg_id
function rpg:arts/swap/m with storage rpg:arts tmp
scoreboard players operation #t rpg_art = @s rpg_art_cls
scoreboard players operation @s rpg_art_cls = @s rpg_art_cl2
scoreboard players operation @s rpg_art_cl2 = #t rpg_art
scoreboard players set @s rpg_art_sq 0
scoreboard players set @s rpg_art_sd 0
function rpg:arts/mirror/all
playsound minecraft:item.armor.equip_iron player @a[distance=..16] ~ ~ ~ 0.8 1.3
execute if score @s rpg_art_sw > #now rpg_art run return 0
scoreboard players operation @s rpg_art_sw = #now rpg_art
scoreboard players add @s rpg_art_sw 100
scoreboard players operation #role rpg_art = @s rpg_art_last
execute unless score #role rpg_art matches 1..5 run scoreboard players set #role rpg_art 1
function rpg:arts/pre
execute if score @s rpg_art_cls matches 1..5 run function rpg:arts/lunge
function rpg:arts/swap/do
scoreboard players set @s rpg_art_hn 3
scoreboard players operation @s rpg_art_ht = #now rpg_art
scoreboard players add @s rpg_art_ht 30
function rpg:arts/post
