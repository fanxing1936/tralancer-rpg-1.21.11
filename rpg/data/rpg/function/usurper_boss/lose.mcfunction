execute at @e[type=minecraft:marker,tag=rpg.usb.center,limit=1] run tellraw @a[distance=..96] ["",{"text":"〖篡夺者〗","color":"#B784D6","bold":true,"italic":false},{"text":"  ","color":"#9C9A94","bold":false,"italic":false},{"text":"没有人来阻止我。","color":"#9C9A94","bold":false,"italic":false}]
# 首领调度：退场钩子（add_bossgen.py）
function rpg:bossgen/b/usurper/on_lose
function rpg:usurper_boss/clear
