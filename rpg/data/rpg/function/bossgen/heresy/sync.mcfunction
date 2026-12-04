execute if score @s rpg_heresy matches ..-1 run scoreboard players set @s rpg_heresy 0
scoreboard players set #hlv rpg_bg 0
execute if score @s rpg_heresy matches 5..19 run scoreboard players set #hlv rpg_bg 1
execute if score @s rpg_heresy matches 20.. run scoreboard players set #hlv rpg_bg 2
scoreboard players add @s rpg_heresy_lv 0
execute if score #hlv rpg_bg = @s rpg_heresy_lv run return 0
scoreboard players operation @s rpg_heresy_lv = #hlv rpg_bg
execute if score #hlv rpg_bg matches 0 run tellraw @s ["",{"text":"〖教廷〗","color":"#FFD85A","bold":true,"italic":false},{"text":"  你的异端值已消退（无）。","color":"#9C9A94","bold":false,"italic":false}]
execute if score #hlv rpg_bg matches 1 run tellraw @s ["",{"text":"〖教廷〗","color":"#FFD85A","bold":true,"italic":false},{"text":"  教廷注意到了你的行迹（被注意）。","color":"#9C9A94","bold":false,"italic":false}]
execute if score #hlv rpg_bg matches 2 run tellraw @s ["",{"text":"〖教廷〗","color":"#FF6B5E","bold":true,"italic":false},{"text":"  你已被圣殿列入火刑通缉名单（被通缉）。","color":"#9C9A94","bold":false,"italic":false}]
data modify storage rpg:bossgen fx set value {boss:"hunt",via:"advent",t:0,n:0}
execute store result storage rpg:bossgen fx.n int 1 run scoreboard players get #hlv rpg_bg
function #rpg:bossgen_fx/state
