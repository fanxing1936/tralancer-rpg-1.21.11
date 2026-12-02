# 退出格斗模式（as/at 玩家）：本体放回原位，暂存的东西全部还回去
function rpg:arts/sync
# 模式里从箱子拿进背包的东西（不是镜像）先丢在脚下，免得被下面清格子清掉
execute if items entity @s container.0 * unless items entity @s container.0 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:0}
execute if items entity @s container.1 * unless items entity @s container.1 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:1}
execute if items entity @s container.2 * unless items entity @s container.2 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:2}
execute if items entity @s container.3 * unless items entity @s container.3 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:3}
execute if items entity @s container.4 * unless items entity @s container.4 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:4}
execute if items entity @s container.5 * unless items entity @s container.5 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:5}
execute if items entity @s container.6 * unless items entity @s container.6 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:6}
execute if items entity @s container.7 * unless items entity @s container.7 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:7}
execute if items entity @s container.8 * unless items entity @s container.8 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:8}
execute if items entity @s container.9 * unless items entity @s container.9 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:9}
execute if items entity @s container.10 * unless items entity @s container.10 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:10}
execute if items entity @s container.11 * unless items entity @s container.11 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:11}
execute if items entity @s container.12 * unless items entity @s container.12 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:12}
execute if items entity @s container.13 * unless items entity @s container.13 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:13}
execute if items entity @s container.14 * unless items entity @s container.14 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:14}
execute if items entity @s container.15 * unless items entity @s container.15 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:15}
execute if items entity @s container.16 * unless items entity @s container.16 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:16}
execute if items entity @s container.17 * unless items entity @s container.17 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:17}
execute if items entity @s container.18 * unless items entity @s container.18 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:18}
execute if items entity @s container.19 * unless items entity @s container.19 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:19}
execute if items entity @s container.20 * unless items entity @s container.20 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:20}
execute if items entity @s container.21 * unless items entity @s container.21 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:21}
execute if items entity @s container.22 * unless items entity @s container.22 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:22}
execute if items entity @s container.23 * unless items entity @s container.23 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:23}
execute if items entity @s container.24 * unless items entity @s container.24 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:24}
execute if items entity @s container.25 * unless items entity @s container.25 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:25}
execute if items entity @s container.26 * unless items entity @s container.26 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:26}
execute if items entity @s container.27 * unless items entity @s container.27 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:27}
execute if items entity @s container.28 * unless items entity @s container.28 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:28}
execute if items entity @s container.29 * unless items entity @s container.29 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:29}
execute if items entity @s container.30 * unless items entity @s container.30 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:30}
execute if items entity @s container.31 * unless items entity @s container.31 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:31}
execute if items entity @s container.32 * unless items entity @s container.32 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:32}
execute if items entity @s container.33 * unless items entity @s container.33 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:33}
execute if items entity @s container.34 * unless items entity @s container.34 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:34}
execute if items entity @s container.35 * unless items entity @s container.35 *[minecraft:custom_data~{rpg_art:{}}] run function rpg:arts/drop {n:35}
summon minecraft:item_display ~ ~ ~ {Tags:["rpg.art.tmp"],view_range:0f}
execute unless entity @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1] run return 0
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
execute store result storage rpg:arts tmp.id int 1 run scoreboard players get @s rpg_fg_id
execute store result storage rpg:arts tmp.home int 1 run scoreboard players get @s rpg_art_home
function rpg:arts/exit_m with storage rpg:arts tmp
kill @e[type=minecraft:item_display,tag=rpg.art.tmp,distance=..3,limit=1]
tag @s remove rpg.art.on
scoreboard players set @s rpg_art_sid 0
scoreboard players set @s rpg_art_dead 0
scoreboard players set @s rpg_art_left 0
scoreboard players set @s rpg_art_rep 0
scoreboard players set @s rpg_art_mc 0
scoreboard players set @s rpg_art_oc 0
playsound minecraft:item.armor.equip_leather player @a[distance=..16] ~ ~ ~ 1.0 0.9
function rpg:arts/say {m:"退出格斗模式"}
