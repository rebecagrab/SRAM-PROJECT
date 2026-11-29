import sys
import pya

PDK = "/home/rebeca/projetos/PDK/IHP-Open-PDK/ihp-sg13g2/libs.tech/klayout/python"

sys.path.insert(0, PDK + "/pycell4klayout-api/source/python")
sys.path.insert(0, PDK)

import cni
import sg13g2_pycell_lib

OUT = "SRAM8T_TOPOLOGICAL_PLACEMENT.gds"

layout = pya.Layout()
layout.dbu = 0.001  # 1 nm

lib = sg13g2_pycell_lib.PyCellLib()
pcell_layout = lib.layout()

top = layout.create_cell("SRAM8T_TOPOLOGICAL_PLACEMENT")

def make_device(name, ptype):
    decl = pcell_layout.pcell_declaration(ptype)
    params = [p.default for p in decl.get_parameters()]

    names = [p.name for p in decl.get_parameters()]

    for i, pname in enumerate(names):
        if pname == "w":
            params[i] = "0.15u"
        elif pname == "l":
            params[i] = "0.13u"
        elif pname == "ng":
            params[i] = 1
        elif pname == "m":
            params[i] = 1

    variant = layout.add_pcell_variant(lib, decl.id(), params)
    cell = layout.cell(variant)
    cell.name = name
    return cell

# Devices
devices = {
    "M1": make_device("M1_NMOS_PULLDOWN", "nmos"),
    "M2": make_device("M2_NMOS_PULLDOWN", "nmos"),
    "M3": make_device("M3_PMOS_PULLUP", "pmos"),
    "M4": make_device("M4_PMOS_PULLUP", "pmos"),
    "M5": make_device("M5_NMOS_WRITE", "nmos"),
    "M6": make_device("M6_NMOS_WRITE", "nmos"),
    "M7": make_device("M7_NMOS_READ", "nmos"),
    "M8": make_device("M8_NMOS_READ", "nmos"),
}

# Candidate topology-based grouping (coordinates in micrometers)
# PMOS pull-ups: upper row
# Core NMOS pull-downs: lower central row
# Write access: adjacent to core
# Read port: grouped at right
placement_um = {
    "M3": (0.0, 2.0),
    "M4": (2.0, 2.0),
    "M1": (0.0, 0.0),
    "M2": (2.0, 0.0),
    "M5": (4.0, 0.0),
    "M6": (6.0, 0.0),
    "M7": (8.0, 0.0),
    "M8": (10.0, 0.0),
}

for name, (x_um, y_um) in placement_um.items():
    x = int(round(x_um / layout.dbu))
    y = int(round(y_um / layout.dbu))
    top.insert(pya.CellInstArray(
        devices[name].cell_index(),
        pya.Trans(x, y)
    ))

# Add device group labels on a separate annotation layer (100/0)
annotation_layer = layout.layer(100, 0)

for name, (x_um, y_um) in placement_um.items():
    x = int(round((x_um + 0.2) / layout.dbu))
    y = int(round((y_um + 0.2) / layout.dbu))
    top.shapes(annotation_layer).insert(
        pya.Text(name, pya.Trans(x, y))
    )

layout.write(OUT)
print("GDS GERADO:", OUT)
print("Dispositivos:", len(devices))
print("Placement candidato criado. Ainda sem routing.")
