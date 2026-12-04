execute as @a[distance=..48,gamemode=!spectator] run function rpg:events/e2/reward
tellraw @a ["",{"text":"〖事件・坠星〗","color":"#FFF2A8","bold":true,"italic":false},{"text":" 𝔉𝔞𝔩𝔩𝔦𝔫𝔤 𝔖𝔱𝔞𝔯","color":"#8F7430","bold":false,"italic":false},{"text":"  ","color":"#9C9A94","bold":false,"italic":false},{"text":"陨星的守卫都倒下了。","color":"#9C9A94","bold":false,"italic":false}]
# 首领调度：坠星收尾判定是否升级为米迦勒「天上争战」（add_bossgen.py）
function rpg:bossgen/michael/from_star
function rpg:events/end
