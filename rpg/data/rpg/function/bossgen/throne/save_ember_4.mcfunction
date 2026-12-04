scoreboard players operation #em_hp4 rpg_bg = #ehp rpg_bg
scoreboard players operation #em_exp4 rpg_bg = #now rpg_bg
scoreboard players operation #em_exp4 rpg_bg += #ember_ttl rpg_bg
execute at @e[type=minecraft:marker,tag=rpg.bg.throne.4,limit=1] run summon minecraft:marker ~ ~1 ~ {Tags:["rpg.bg.ember","rpg.bg.ember.4"]}
tellraw @a[distance=..64] ["",{"text":"〖别西卜〗","color":"#B5D957","bold":true,"italic":false},{"text":"  别西卜消散并在祭坛留下余烬——在余烬熄灭前返回即可按残余血量续打。","color":"#9C9A94","bold":false,"italic":false}]
data modify storage rpg:bossgen fx set value {boss:"lord4",via:"ritual",t:0,n:4}
function #rpg:bossgen_fx/retreat
