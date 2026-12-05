# 宏参数：id（"A"|"B"|"C"|"D"），模拟前端过场结束并触发 #rpg:lufinal/cut_end（空壳联调用）
scoreboard players set #cut rpg_lufinal 0
$data modify storage rpg:lufinal last_cut set value "$(id)"
function #rpg:lufinal/cut_end
