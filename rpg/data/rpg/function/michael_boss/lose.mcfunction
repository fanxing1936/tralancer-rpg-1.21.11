execute at @e[type=minecraft:marker,tag=rpg.mkb.center,limit=1,predicate=!rpg:in_prologue] run execute unless score #pro rpg_mk matches 1 run tellraw @a[distance=..96] ["",{"text":"〖","color":"#FF805F","bold":true,"italic":false},{"text":"天使长 ","color":"#FFD0BD","bold":true,"italic":false},{"text":"米迦勒","color":"#FFF5EE","bold":true,"italic":false},{"text":"〗","color":"#FF805F","bold":true,"italic":false},{"text":"  ","color":"#9C9A94","bold":false,"italic":false},{"text":"审判已定。","color":"#9C9A94","bold":false,"italic":false}]
# 首领调度：退场钩子（add_bossgen.py）
function rpg:bossgen/b/michael/on_lose
function rpg:michael_boss/clear
