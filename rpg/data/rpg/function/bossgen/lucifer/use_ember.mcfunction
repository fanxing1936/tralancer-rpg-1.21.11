advancement revoke @s only rpg:bossgen/use_ember
execute if entity @s[tag=rpg.art.on] unless items entity @s weapon.mainhand *[minecraft:custom_data~{rpg_art:{k:9}}] run return 0
execute if score @s rpg_bg_u matches 1.. run return 0
scoreboard players set @s rpg_bg_u 10
# 检查是否在主世界无底坑（rpg:abyss 或 rpg:abyss_pit）内；别处献祭播 U06
scoreboard players set #in_abyss rpg_bg 0
execute if dimension minecraft:overworld if biome ~ ~ ~ rpg:abyss run scoreboard players set #in_abyss rpg_bg 1
execute if dimension minecraft:overworld if biome ~ ~ ~ rpg:abyss_pit run scoreboard players set #in_abyss rpg_bg 1
execute if score #in_abyss rpg_bg matches 0 run return run function rpg:lufinal/say/u06
# 核对是否集齐全部 7 枚不同柱位的七罪余烬（不在此刻消耗；只在胜利时消耗）
scoreboard players set #em_have rpg_bg 0
execute store result score #ec rpg_bg run clear @s minecraft:blaze_powder[minecraft:custom_data~{rpg_bg_ember:1}] 0
execute if score #ec rpg_bg matches 1.. run scoreboard players add #em_have rpg_bg 1
execute store result score #ec rpg_bg run clear @s minecraft:blaze_powder[minecraft:custom_data~{rpg_bg_ember:2}] 0
execute if score #ec rpg_bg matches 1.. run scoreboard players add #em_have rpg_bg 1
execute store result score #ec rpg_bg run clear @s minecraft:blaze_powder[minecraft:custom_data~{rpg_bg_ember:3}] 0
execute if score #ec rpg_bg matches 1.. run scoreboard players add #em_have rpg_bg 1
execute store result score #ec rpg_bg run clear @s minecraft:blaze_powder[minecraft:custom_data~{rpg_bg_ember:4}] 0
execute if score #ec rpg_bg matches 1.. run scoreboard players add #em_have rpg_bg 1
execute store result score #ec rpg_bg run clear @s minecraft:blaze_powder[minecraft:custom_data~{rpg_bg_ember:5}] 0
execute if score #ec rpg_bg matches 1.. run scoreboard players add #em_have rpg_bg 1
execute store result score #ec rpg_bg run clear @s minecraft:blaze_powder[minecraft:custom_data~{rpg_bg_ember:6}] 0
execute if score #ec rpg_bg matches 1.. run scoreboard players add #em_have rpg_bg 1
execute store result score #ec rpg_bg run clear @s minecraft:blaze_powder[minecraft:custom_data~{rpg_bg_ember:7}] 0
execute if score #ec rpg_bg matches 1.. run scoreboard players add #em_have rpg_bg 1
execute unless score #em_have rpg_bg matches 7 run return run tellraw @s ["",{"text":"〖撒旦出坑〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  七罪余烬尚未齐备（需集齐全部七位领主各一枚）。","color":"#9C9A94","bold":false,"italic":false}]
execute if score #fight rpg_lub matches 1 run return run tellraw @s ["",{"text":"〖撒旦出坑〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  无底坑中已经有一场终战正在进行。","color":"#9C9A94","bold":false,"italic":false}]
execute unless score #cut rpg_lufinal matches 0 run return run tellraw @s ["",{"text":"〖撒旦出坑〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  终战过场正在进行中。","color":"#9C9A94","bold":false,"italic":false}]
scoreboard players add @s rpg_bg_cd_lucifer 0
execute if score @s rpg_bg_cd_lucifer > #now rpg_bg run return run function rpg:bossgen/b/lucifer/msg_pcd
# 献祭成功：记录调度状态、给无底坑群系内所有玩家 30 秒跳坑免摔伤（U05），再播过场 A（cut_end A 在坑心生成一阶段）
scoreboard players add #seq rpg_bg 1
scoreboard players operation #seq_lucifer rpg_bg = #seq rpg_bg
scoreboard players set #nat_lucifer rpg_bg 1
scoreboard players set #st_lucifer rpg_bg 5
scoreboard players operation #h_lucifer rpg_bg = @s rpg_bg_id
function rpg:bossgen/b/lucifer/set_pcd
tag @s add rpg.bg.luc_sacrifice
scoreboard players set #abyss_spawn rpg_lub 1
execute as @a at @s if dimension minecraft:overworld run function rpg:bossgen/lucifer/grant_abyss_nofall
function rpg:lufinal/cut/play {id:"A"}
data modify storage rpg:bossgen fx set value {boss:"lucifer",via:"ritual",t:0,n:0}
function #rpg:bossgen_fx/item_use
