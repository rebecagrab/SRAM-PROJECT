import pya

SOURCE = "SRAM8T_TOPOLOGICAL_PLACEMENT.gds"
OUTPUT = "SRAM8T_FINAL.gds"

ly = pya.Layout()
ly.read(SOURCE)

src_top = ly.cell("SRAM8T_TOPOLOGICAL_PLACEMENT")
if src_top is None:
    raise RuntimeError("Top cell de origem nao encontrada")

# Recupera as instancias reais da top cell
source_instances = list(src_top.each_inst())

if len(source_instances) != 8:
    raise RuntimeError(f"Esperadas 8 instancias; encontradas {len(source_instances)}")

# No GDS de origem: 2 PMOS + 6 NMOS
names = ["M3", "M4", "M1", "M2", "M5", "M6", "M7", "M8"]

# Nova top cell
top = ly.create_cell("SRAM8T_FINAL")
label_layer = ly.layer(100, 0)

for name, original in zip(names, source_instances):
    master = original.cell

    # Wrapper independente por transistor
    wrapper = ly.create_cell(name + "_DEVICE")

    # Preservar geometria original do master
    wrapper.insert(
        pya.CellInstArray(
            master.cell_index(),
            pya.Trans()
        )
    )

    # Reaproveitar a transformacao original
    top.insert(
        pya.CellInstArray(
            wrapper.cell_index(),
            original.trans
        )
    )

    # Label
    bbox = wrapper.bbox()
    center_x = (bbox.left + bbox.right) // 2
    center_y = (bbox.bottom + bbox.top) // 2

    top.shapes(label_layer).insert(
        pya.Text(name, pya.Trans(center_x, center_y))
    )

ly.write(OUTPUT)

print("=" * 40)
print("SRAM8T_FINAL GDS")
print("=" * 40)
print("Arquivo:", OUTPUT)
print("Devices:", len(list(top.each_inst())))
print("Wrappers individualizados: 8")
print("GDS criado.")
