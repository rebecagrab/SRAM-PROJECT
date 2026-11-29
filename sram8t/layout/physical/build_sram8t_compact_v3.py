import pya
import math

src = "SRAM8T_PLACEMENT_V2.gds"
out = "SRAM8T_COMPACT_V3.gds"

ly = pya.Layout()
ly.read(src)
ly.dbu = 0.001

top_old = ly.cell("SRAM8T_PLACEMENT_V2")
top = ly.create_cell("SRAM8T_COMPACT_V3")

# Masters oficiais preservados
nmos = ly.cell("nmos")
pmos = ly.cell("pmos")

# Distância alvo entre bounding boxes (0,20 um)
gap = 20000  # DBU (1 DBU = 1 nm)

def place_row(master, count, y, start_x=0):
    x = start_x
    for i in range(count):
        bbox = master.bbox()
        top.insert(pya.CellInstArray(
            master.cell_index(),
            pya.Trans(x - bbox.left, y - bbox.bottom)
        ))
        x += bbox.width() + gap
    return x

# PMOS upper row
pmos_bbox = pmos.bbox()
place_row(pmos, 2, 220000)

# NMOS lower row: six devices
nmos_bbox = nmos.bbox()
place_row(nmos, 6, 0)

# Labels de referência
label_layer = ly.layer(100, 0)
labels = [
    ("M3", 0, 220000),
    ("M4", 1700000, 220000),
    ("M1", 0, 0),
    ("M2", 1070000, 0),
    ("M5", 2140000, 0),
    ("M6", 3210000, 0),
    ("M7", 4280000, 0),
    ("M8", 5350000, 0),
]

for name, x, y in labels:
    top.shapes(label_layer).insert(
        pya.Text(name, pya.Trans(x + 200000, y + 200000))
    )

ly.write(out)
print("Gerado:", out)
print("Bounding box:", top.bbox())
print("Compactação geométrica preliminar concluída.")
