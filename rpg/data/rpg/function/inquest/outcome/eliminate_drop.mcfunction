execute if score @s rpg_dm_lord matches 1 as @p[distance=..20] run function rpg:inquest/give/core1
execute if score @s rpg_dm_lord matches 2 as @p[distance=..20] run function rpg:inquest/give/core2
execute if score @s rpg_dm_lord matches 3 as @p[distance=..20] run function rpg:inquest/give/core3
execute if score @s rpg_dm_lord matches 4 as @p[distance=..20] run function rpg:inquest/give/core4
execute if score @s rpg_dm_lord matches 5 as @p[distance=..20] run function rpg:inquest/give/core5
execute if score @s rpg_dm_lord matches 6 as @p[distance=..20] run function rpg:inquest/give/core6
execute if score @s rpg_dm_lord matches 7 as @p[distance=..20] run function rpg:inquest/give/core7
scoreboard players add @a[distance=..20,gamemode=!spectator] rpg_ex_dxp 25
tellraw @a[distance=..24,gamemode=!spectator] ["",{"text":"〖裁决・消灭〗","color":"#C04A3C","bold":true,"italic":false},{"text":" 𝔄𝔫𝔫𝔦𝔥𝔦𝔩𝔞𝔱𝔢","color":"#8F7430","bold":false,"italic":false},{"text":"  ","color":"#9C9A94","bold":false,"italic":false},{"text":"恶魔形体崩解，留下完整武器核心。","color":"#9C9A94","italic":false}]
# 首领调度：七柱结案、余烬与首杀记账（add_bossgen.py）
tag @p[distance=..20] add rpg.bg.vp
function rpg:bossgen/verdict/dispatch_any
function rpg:taint/demon_boom
