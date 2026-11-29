import pya

src = "SRAM8T_PLACEMENT_V2.gds"
out = "SRAM8T_INDIVIDUAL_V5.gds"

ly = pya.Layout()
ly.read(src)
top_old = ly.cell("SRAM8T_PLACEMENT_V2")

nmos = ly.cell("nmos")
pmos = ly.cell("pmos")

top = ly.create_cell("SRAM8T_INDIVIDUAL_V5")
label_layer = ly.layer(100, 0)

devices = [
    ("M1", nmos, 0, 0),
    ("M2", nmos, 1000, 0),
    ("M3", pmos, 0, 1500),
    ("M4", pmos, 1800, 1500),
    ("M5", nmos, 2000, 0),
    ("M6", nmos, 3000, 0),
    ("M7", nmos, 4000, 0),
    ("M8", nmos, 5000, 0),
]

for name, master, x_um, y_um in devices:
    wrapper = ly.create_cell(name + "_WRAPPER")
    wrapper.insert(pya.CellInstArray(
        master.cell_index(),
        pya.Trans(0, 0)
    ))

    x = int(x_um / ly.dbu)
    y = int(y_um / ly.dbu)

    top.insert(pya.CellInstArray(
        wrapper.cell_index(),
        pya.Trans(x, y)
    ))

    top.shapes(label_layer).insert(
        pya.Text(name, pya.Trans(x + 200, y + 200))
    )

ly.write(out)
print("Gerado:", out)
print("8 wrappers individuais criados.")
