import pya

ly = pya.Layout()
ly.read("SRAM8T_PLACEMENT_V2.gds")
ly.dbu = 0.001

nmos = ly.cell("nmos")
pmos = ly.cell("pmos")
top = ly.create_cell("SRAM8T_COMPACT_V4")

gap = 200  # 0.20 um = 200 DBU

label_layer = ly.layer(100, 0)

# 2 PMOS, upper row
x = 0
for name in ["M3", "M4"]:
    b = pmos.bbox()
    trans = pya.Trans(x - b.left, 1500 - b.bottom)  # row at 1.5 um
    top.insert(pya.CellInstArray(pmos.cell_index(), trans))
    top.shapes(label_layer).insert(
        pya.Text(name, pya.Trans(x + 200, 1800))
    )
    x += b.width() + gap

# 6 NMOS, lower row
x = 0
for name in ["M1", "M2", "M5", "M6", "M7", "M8"]:
    b = nmos.bbox()
    trans = pya.Trans(x - b.left, -b.bottom)
    top.insert(pya.CellInstArray(nmos.cell_index(), trans))
    top.shapes(label_layer).insert(
        pya.Text(name, pya.Trans(x + 200, 700))
    )
    x += b.width() + gap

out = "SRAM8T_COMPACT_V4.gds"
ly.write(out)

print("Gerado:", out)
print("BBox (um):", top.bbox().width()*ly.dbu, "x", top.bbox().height()*ly.dbu)
print("Instancias:", sum(1 for i in top.each_inst()))
