scoreboard players set #tide rpg_ev 0
tellraw @a ["",{"text":"〖事件・罪潮之夜〗","color":"#C77298","bold":true,"italic":false},{"text":" 𝔗𝔦𝔡𝔢 𝔬𝔣 𝔖𝔦𝔫","color":"#8F7430","bold":false,"italic":false},{"text":"  ","color":"#9C9A94","bold":false,"italic":false},{"text":"潮水退了。","color":"#9C9A94","bold":false,"italic":false}]
# 首领调度：罪潮之夜收尾判定是否升级为「罪潮领主」（add_bossgen.py）
function rpg:bossgen/tide_lord/check
