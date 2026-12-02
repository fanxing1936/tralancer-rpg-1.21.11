# 进入格斗模式（as/at 玩家）：主手得是武器
execute if entity @s[tag=rpg.art.on] run return 0
execute if entity @s[tag=rpg.ob] run return 0
execute if entity @s[tag=rpg.dt.me] run return run function rpg:arts/say {m:"达阿特试炼里不能进格斗模式"}
execute if entity @s[gamemode=spectator] run return 0
function rpg:arts/cls/mainhand
function rpg:arts/cls/offhand
execute if score #m rpg_art matches 0 run return run function rpg:arts/say {m:"主手要拿着武器"}
execute unless score @s rpg_fg_id matches 1.. run function rpg:forge/new_id
summon minecraft:item_display ~ ~ ~ {Tags:["rpg.art.tmp"],view_range:0f}
execute unless entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] run return 0
execute store result score @s rpg_art_home run data get entity @s SelectedItemSlot
execute store result storage rpg:arts tmp.id int 1 run scoreboard players get @s rpg_fg_id
execute store result storage rpg:arts tmp.sel int 1 run scoreboard players get @s rpg_art_home
function rpg:arts/enter_m with storage rpg:arts tmp
kill @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1]
scoreboard players add #sid rpg_art 1
scoreboard players operation @s rpg_art_sid = #sid rpg_art
scoreboard players operation @s rpg_art_cls = #m rpg_art
scoreboard players operation @s rpg_art_cl2 = #o rpg_art
item replace entity @s container.0 with minecraft:air
item replace entity @s container.1 with minecraft:air
item replace entity @s container.2 with minecraft:air
item replace entity @s container.3 with minecraft:air
item replace entity @s container.4 with minecraft:air
item replace entity @s container.5 with minecraft:air
item replace entity @s container.6 with minecraft:air
item replace entity @s container.7 with minecraft:air
item replace entity @s container.8 with minecraft:air
item replace entity @s container.9 with minecraft:air
item replace entity @s container.10 with minecraft:air
item replace entity @s container.11 with minecraft:air
item replace entity @s container.12 with minecraft:air
item replace entity @s container.13 with minecraft:air
item replace entity @s container.14 with minecraft:air
item replace entity @s container.15 with minecraft:air
item replace entity @s container.16 with minecraft:air
item replace entity @s container.17 with minecraft:air
item replace entity @s container.18 with minecraft:air
item replace entity @s container.19 with minecraft:air
item replace entity @s container.20 with minecraft:air
item replace entity @s container.21 with minecraft:air
item replace entity @s container.22 with minecraft:air
item replace entity @s container.23 with minecraft:air
item replace entity @s container.24 with minecraft:air
item replace entity @s container.25 with minecraft:air
item replace entity @s container.26 with minecraft:air
item replace entity @s container.27 with minecraft:air
item replace entity @s container.28 with minecraft:air
item replace entity @s container.29 with minecraft:air
item replace entity @s container.30 with minecraft:air
item replace entity @s container.31 with minecraft:air
item replace entity @s container.32 with minecraft:air
item replace entity @s container.33 with minecraft:air
item replace entity @s container.34 with minecraft:air
item replace entity @s container.35 with minecraft:air
item replace entity @s weapon.offhand with minecraft:air
tag @s add rpg.art.on
scoreboard players operation @s rpg_art_k = @s rpg_art_home
scoreboard players add @s rpg_art_k 1
execute if score @s rpg_art_k matches 6.. run scoreboard players set @s rpg_art_k 0
scoreboard players set @s rpg_art_buf 0
scoreboard players set @s rpg_art_rep 0
scoreboard players set @s rpg_art_cnt 0
scoreboard players set @s rpg_art_sq 0
scoreboard players set @s rpg_art_sd 0
scoreboard players set @s rpg_art_last 0
scoreboard players set @s rpg_art_lk 0
scoreboard players set @s rpg_art_win 0
scoreboard players add @s rpg_art_hi 0
scoreboard players add @s rpg_art_sw 0
scoreboard players add @s rpg_art_ht 0
scoreboard players set @s rpg_art_dead 0
scoreboard players set @s rpg_art_left 0
function rpg:arts/mirror/all
playsound minecraft:item.armor.equip_netherite player @a[distance=..16] ~ ~ ~ 1.0 0.8
playsound minecraft:block.anvil.land player @a[distance=..16] ~ ~ ~ 0.4 1.6
particle minecraft:crit ~ ~1 ~ 0.4 0.6 0.4 0.2 20
function rpg:arts/say {m:"进入格斗模式：选 1–5 格右键放技能，第 9 格右键用武器主动技，F 换手，Shift+F 退出"}
