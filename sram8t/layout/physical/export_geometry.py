import pya
import csv

src = "SRAM8T_TOPOLOGICAL_PLACEMENT.gds"
out = "SRAM8T_GEOMETRY_REPORT.csv"

layout = pya.Layout()
layout.read(src)

top = layout.top_cell()
layers = [(1,0),(5,0),(6,0),(8,0),(19,0),(10,0),(29,0)]

with open(out, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Cell","Instance","Layer","X1_um","Y1_um","X2_um","Y2_um"])

    for idx, inst in enumerate(top.each_inst()):
        cell = inst.cell
        trans = inst.trans

        for layer_pair in layers:
            li = layout.layer(*layer_pair)
            if li < 0:
                continue

            for shape in cell.shapes(li).each():
                if not shape.is_box():
                    continue

                box = trans * shape.box
                dbu = layout.dbu

                w.writerow([
                    cell.name,
                    f"inst_{idx}",
                    f"{layer_pair[0]}/{layer_pair[1]}",
                    box.left * dbu,
                    box.bottom * dbu,
                    box.right * dbu,
                    box.top * dbu
                ])

print("Relatório gerado:", out)
