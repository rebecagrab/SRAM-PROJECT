import pya

ly = pya.Layout()
ly.read("SRAM8T_FINAL.gds")

top = ly.cell("SRAM8T_FINAL")
if top is None:
    raise RuntimeError("SRAM8T_FINAL nao encontrada")

print("=== SRAM8T_FINAL ===")
print("Top:", top.name)
print("Devices:", top.child_cells())

for inst in top.each_inst():
    print(
        "Wrapper:", inst.cell.name,
        "| Master:", list(inst.cell.each_inst())[0].cell.name,
        "| Transform:", inst.trans
    )

print("\nBBox (um):")
b = top.bbox()
print(
    round(b.width() * ly.dbu, 3),
    "x",
    round(b.height() * ly.dbu, 3)
)
