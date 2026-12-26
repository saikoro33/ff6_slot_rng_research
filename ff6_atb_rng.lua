function showeneATB(EneID)
	local mATB0 = memory.readbyte(0x3221 + (EneID*2) ,"WRAM")
	local sATB0 = mATB0/13
    local dy = 10
	--gui.text(5,32 + EneID*14 ,EneID,color)
	gui.drawBox(10,18+EneID*7+dy,29,21+EneID*7+dy,"red","clear")
	gui.drawBox(10,18+EneID*7+dy,10+sATB0,21+EneID*7+dy,"red","yellow")

end

function show_seed()
	local battle_rng_seed = memory.readbyte(0x00BE ,"WRAM")
	local slot_rng_seed = memory.readbyte(0x0072 ,"WRAM")
    local text = string.format("RNG = %X , SLOT = %X",battle_rng_seed,slot_rng_seed)
	gui.text(5,33 ,text,color)

end

while (true) do
    show_seed()
    for i=0,5 do
        showeneATB(i)
    end
emu.frameadvance()
end