# L01 lucifer：又一个被七罪领来的人。跪下，或者站着死。
function rpg:lufinal/aud
bossbar set rpg:lufinal_zh name [{"translate":"rpg.lufinal.who.lucifer.zh","fallback":"〖路西法〗","color":"#F2E6B8","italic":false,"bold":true},{"translate":"rpg.lufinal.L01.zh","fallback":"又一个被七罪领来的人。跪下，或者站着死。","color":"#FFFFFF","italic":false}]
bossbar set rpg:lufinal_en name [{"translate":"rpg.lufinal.who.lucifer.en","fallback":"Lucifer","color":"#F2E6B8","italic":false,"bold":true},{"text":": ","color":"#F2E6B8","bold":true},{"translate":"rpg.lufinal.L01.en","fallback":"Another soul the Seven led to me. Kneel, or die standing.","color":"#D8D2C4","italic":false}]
bossbar set rpg:lufinal_zh visible true
bossbar set rpg:lufinal_en visible true
scoreboard players set #sub rpg_lufinal 118
scoreboard players set #subn rpg_lufinal 1
execute as @a[tag=rpg.luf.aud] at @s run playsound rpg:vo.lufinal.l01 voice @s ~ ~ ~ 1 1
