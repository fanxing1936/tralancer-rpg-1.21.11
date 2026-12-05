# 播过场（宏 id："A" "B" "C" "D"）。由 lufinal_cut.py 生成。
$data modify storage rpg:lufinal cutreq set value "$(id)"
function rpg:lufinal/cut/anchor
execute if data storage rpg:lufinal {cutreq:"A"} run return run function rpg:lufinal/cut/start/a
execute if data storage rpg:lufinal {cutreq:"B"} run return run function rpg:lufinal/cut/start/b
execute if data storage rpg:lufinal {cutreq:"C"} run return run function rpg:lufinal/cut/start/c
execute if data storage rpg:lufinal {cutreq:"D"} run return run function rpg:lufinal/cut/start/d
