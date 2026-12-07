gds read layout/physical/SRAM8T_FINAL.gds

puts "\n=== TOP CELLS ==="
puts [cellname list topcells]

puts "\n=== ALL CELLS ==="
puts [cellname list allcells]

puts "\n=== INSTANCES DO TOP ==="
puts [cellname list instances SRAM8T_FINAL]

puts "\n=== CHILDREN DO TOP ==="
puts [cellname list children SRAM8T_FINAL]

quit -noprompt
