execute if score @s rpg_art_dead matches 1.. run return run function rpg:arts/exit
execute if score @s rpg_art_left matches 1.. run return run function rpg:arts/exit
execute if entity @s[tag=rpg.ob] run return run function rpg:arts/exit
execute if entity @s[tag=rpg.dt.me] run return run function rpg:arts/exit
execute if entity @s[gamemode=spectator] run return run function rpg:arts/exit
# F：副手里出现了主武器的镜像
execute if items entity @s weapon.offhand *[minecraft:custom_data~{rpg_art:{}}] unless items entity @s weapon.offhand *[minecraft:custom_data~{rpg_art:{k:0}}] run return run function rpg:arts/swap/event
# 空手（第 6–9 格）按 F：副武器到了主手
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{rpg_art:{o:1b}}] run return run function rpg:arts/swap/event
# 战斗模式下不能拾取掉落物（用户 2026-12-01）：身边的掉落物一直保持拾取冷却
execute as @e[type=minecraft:item,distance=..4] run data modify entity @s PickupDelay set value 10s
scoreboard players set #k rpg_art 0
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{rpg_art:{k:1}}] run scoreboard players set #k rpg_art 1
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{rpg_art:{k:2}}] run scoreboard players set #k rpg_art 2
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{rpg_art:{k:3}}] run scoreboard players set #k rpg_art 3
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{rpg_art:{k:4}}] run scoreboard players set #k rpg_art 4
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{rpg_art:{k:5}}] run scoreboard players set #k rpg_art 5
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{rpg_art:{k:9}}] run scoreboard players set #k rpg_art 9
execute if score #k rpg_art matches 0 run function rpg:arts/empty
execute if score #k rpg_art matches 1.. unless score #k rpg_art = @s rpg_art_k run function rpg:arts/sel
execute if score @s rpg_art_buf matches 1.. if score @s rpg_art_lock <= #now rpg_art run function rpg:arts/buf
execute if score @s rpg_art_rep matches 1.. if score @s rpg_art_rept <= #now rpg_art run function rpg:arts/rep/step
function rpg:arts/glint/check
execute if score #t10 rpg_art matches 0 run function rpg:arts/sync
