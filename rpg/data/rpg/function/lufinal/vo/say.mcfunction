# 战斗台词（宏 id，如 "L02"）：每场只播一次音，再叫只出字幕；正在说就排队
execute if score #cut rpg_lufinal matches 1.. run return 0
$data modify storage rpg:lufinal say set value "$(id)"
execute if score #sub rpg_lufinal matches 1.. run return run data modify storage rpg:lufinal q append from storage rpg:lufinal say
function rpg:lufinal/vo/pick
