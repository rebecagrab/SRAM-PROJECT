gds read layout/physical/SRAM8T_FINAL.gds

foreach c {
    SRAM8T_FINAL
    M1_DEVICE
    M2_DEVICE
    M3_DEVICE
    M4_DEVICE
    M5_DEVICE
    M6_DEVICE
    M7_DEVICE
    M8_DEVICE
} {
    puts "\n========== $c =========="
    puts "FILHAS:"
    puts [cellname list children $c]
    puts "INSTANCIAS:"
    puts [cellname list instances $c]
}

quit -noprompt
