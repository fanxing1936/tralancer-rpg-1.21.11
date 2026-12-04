# 战场空了：这一场作废，重新用指令召唤。
tellraw @a[distance=..48] ["",{"text":"〖教皇〗","color":"#C9A646","bold":true,"italic":false},{"text":" 𝔗𝔥𝔢 𝔓𝔬𝔭𝔢","color":"#8F7430","bold":false,"italic":false},{"text":"  ","color":"#9C9A94","bold":false,"italic":false},{"text":"异端逃离了圣座。审判中止。","color":"#9C9A94","bold":false,"italic":false}]
# 首领调度：退场钩子（add_bossgen.py）
function rpg:bossgen/b/pope/on_lose
function rpg:pope_fight/clear
