execute at @e[type=minecraft:marker,tag=rpg.jqb.center,limit=1] run tellraw @a[distance=..96] ["",{"text":"〖","color":"#C8102E","bold":true,"italic":false},{"text":"雅克","color":"#F2F2F2","bold":true,"italic":false},{"text":"〗","color":"#C8102E","bold":true,"italic":false},{"text":"  ","color":"#9C9A94","bold":false,"italic":false},{"text":"退下吧。圣殿不追逃兵。","color":"#9C9A94","bold":false,"italic":false}]
# 首领调度：退场钩子（add_bossgen.py）
function rpg:bossgen/b/jacques/on_lose
function rpg:jacques_boss/clear
