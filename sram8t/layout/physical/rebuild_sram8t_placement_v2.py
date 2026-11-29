import sys
import pya

PDK = "/home/rebeca/projetos/PDK/IHP-Open-PDK/ihp-sg13g2/libs.tech/klayout/python"
sys.path.insert(0, PDK + "/pycell4klayout-api/source/python")
sys.path.insert(0, PDK)

import cni
import sg13g2_pycell_lib

layout = pya.Layout()
layout.dbu = 0.001

lib = sg13g2_pycell_lib.PyCellLib()
pl = lib.layout()

top = layout.create_cell("SRAM8T_PLACEMENT_V2")

def create_mos(kind):
    decl = pl.pcell_declaration(kind)
    params = [p.default for p in decl.get_parameters()]
    for i, p in enumerate(decl.get_parameters()):
        if p.name == "w":
            params[i] = "0.15u"
        elif p.name == "l":
            params[i] = "0.13u"
        elif p.name in ("ng", "m"):
            params[i] = 1
    idx = layout.add_pcell_variant(lib, decl.id(), params)
    return layout.cell(idx)

nmos = create_mos("nmos")
pmos = create_mos("pmos")

# Candidate placement, units: um
pos = {
    "M3": (0, 2, "P"),
    "M4": (2, 2, "P"),
    "M1": (0, 0, "N"),
    "M2": (2, 0, "N"),
    "M5": (4, 0, "N"),
    "M6": (6, 0, "N"),
    "M7": (8, 0, "N"),
    "M8": (10, 0, "N"),
}

label_layer = layout.layer(100, 0)

for name, (x, y, typ) in pos.items():
    master = pmos if typ == "P" else nmos
    trans = pya.Trans(int(x / layout.dbu), int(y / layout.dbu))
    top.insert(pya.CellInstArray(master.cell_index(), trans))

    label = pya.Text(name, pya.Trans(
        int((x + 0.2) / layout.dbu),
        int((y + 0.2) / layout.dbu)
    ))
    top.shapes(label_layer).insert(label)

out = "SRAM8T_PLACEMENT_V2.gds"
layout.write(out)
print("Gerado:", out)
print("NMOS master:", nmos.name)
print("PMOS master:", pmos.name)
print("Instancias:", len(pos))
