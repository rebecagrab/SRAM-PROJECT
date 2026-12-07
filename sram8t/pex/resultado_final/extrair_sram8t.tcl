gds read ../../layout/physical/SRAM8T_FINAL.gds

puts "\n=== SELECIONANDO SRAM8T_FINAL ==="
load SRAM8T_FINAL
select top cell

puts "\n=== CONFIGURANDO EXTRACAO ==="
extract do local
extract style ngspice()

puts "\n=== EXTRAINDO HIERARQUIA ==="
extract all

puts "\n=== CELULAS EXTRAIDAS ==="
cellname list allcells

quit -noprompt
