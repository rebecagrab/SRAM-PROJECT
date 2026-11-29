import pya

SRC = "SRAM8T_TOPOLOGICAL_PLACEMENT.gds"
OUT = "SRAM8T_ROUTE_CANDIDATE.gds"

ly = pya.Layout()
ly.read(SRC)
ly.dbu = 0.001
top = ly.top_cell()
dbu = ly.dbu

# SG13G2 layers
L_CONT = ly.layer(6, 0)
L_M1   = ly.layer(8, 0)
L_V1   = ly.layer(19, 0)
L_M2   = ly.layer(10, 0)
L_POLY = ly.layer(5, 0)

def u(v):
    return int(round(v / dbu))

def box(layer, x1, y1, x2, y2):
    top.shapes(layer).insert(pya.Box(u(x1),u(y1),u(x2),u(y2)))

def wire_h(y, x1, x2, w=0.30):
    box(L_M2, min(x1,x2), y-w/2, max(x1,x2), y+w/2)

def wire_v(x, y1, y2, w=0.30):
    box(L_M2, x-w/2, min(y1,y2), x+w/2, max(y1,y2))

def via(x,y):
    box(L_V1, x-0.095, y-0.095, x+0.095, y+0.095)

# Device coordinates from the confirmed placement
devices = {
    "M3": (0.0,2.0,"PMOS"),
    "M4": (2.0,2.0,"PMOS"),
    "M1": (0.0,0.0,"NMOS"),
    "M2": (2.0,0.0,"NMOS"),
    "M5": (4.0,0.0,"NMOS"),
    "M6": (6.0,0.0,"NMOS"),
    "M7": (8.0,0.0,"NMOS"),
    "M8": (10.0,0.0,"NMOS"),
}

# Left diffusion contact = Source, right diffusion contact = Drain
nets = {
    "GND": [("M1","S"),("M2","S"),("M8","S")],
    "VDD": [("M3","S"),("M4","S")],
    "Q":   [("M1","D"),("M3","D"),("M5","D"),("M8","G")],
    "QB":  [("M2","D"),("M4","D"),("M6","D"),("M1","G"),("M3","G")],
    "BL":  [("M5","S")],
    "BLB": [("M6","S")],
    "WWL": [("M5","G"),("M6","G")],
    "RBL": [("M7","D")],
    "RWL": [("M7","G")],
    "net1":[("M7","S"),("M8","D")],
}

# Coordinates of existing diffusion contacts
# Based on geometry report: left contact is S, right is D.
term_xy = {}
for name,(x,y,typ) in devices.items():
    if typ == "PMOS":
        cy = y + 2.15
    else:
        cy = y + 0.15
    term_xy[(name,"S")] = (x+0.15,cy)
    term_xy[(name,"D")] = (x+0.72,cy)
    term_xy[(name,"G")] = (x+0.435,cy)

# Route candidates on M2: separate horizontal bus levels
tracks = {
    "GND": -0.65,
    "VDD":  2.85,
    "Q":    3.30,
    "QB":   3.75,
    "BL":  -1.10,
    "BLB": -1.55,
    "WWL": -2.00,
    "RBL": -2.45,
    "RWL": -2.90,
    "net1": -3.35,
}

# Add M1 landing pads + Via1 for diffusion contacts.
# Candidate via dimensions are estimated and require DRC refinement.
for net,items in nets.items():
    ytrack = tracks[net]
    xs = []

    for dev,pin in items:
        x,y = term_xy[(dev,pin)]
        xs.append(x)

        # M1 pad at the contact
        box(L_M1, x-0.15, y-0.15, x+0.15, y+0.15)
        via(x,y)

        # Vertical M2 branch to the net track
        wire_v(x,y,ytrack)

    if xs:
        wire_h(ytrack,min(xs)-0.20,max(xs)+0.20)

# Labels on the route layer (annotations only)
label_layer = ly.layer(100,0)
for net,y in tracks.items():
    top.shapes(label_layer).insert(pya.Text(net,pya.Trans(u(-0.4),u(y))))

ly.write(OUT)
print("CANDIDATO GERADO:", OUT)
print("Placement preservado:", SRC)
print("Aviso: vias/contatos e roteamento precisam de DRC/LVS.")
