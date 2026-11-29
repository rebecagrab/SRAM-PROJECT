import pya

ly = pya.Layout()
ly.read("SRAM8T_COMPACT_V4.gds")
top = ly.cell("SRAM8T_COMPACT_V4")

instances = []
for inst in top.each_inst():
    b = inst.cell.bbox().transformed(inst.trans)
    instances.append((inst.cell.name, b))

print("=== SRAM8T COMPACT V4 ===")
print("Total de dispositivos:", len(instances))
print("Bounding box geral:", top.bbox())
print("Dimensões:", top.bbox().width()*ly.dbu, "x", top.bbox().height()*ly.dbu, "um")

print("\n=== DISTÂNCIAS ENTRE DISPOSITIVOS ===")
for i, (name1, b1) in enumerate(instances):
    for name2, b2 in instances[i+1:]:
        dx = max(b2.left-b1.right, b1.left-b2.right, 0)
        dy = max(b2.bottom-b1.top, b1.bottom-b2.top, 0)
        if dx == 0 and dy == 0:
            status = "POSSÍVEL SOBREPOSIÇÃO"
        else:
            status = f"dx={dx*ly.dbu:.3f} um | dy={dy*ly.dbu:.3f} um"
        print(f"{name1} x {name2}: {status}")
