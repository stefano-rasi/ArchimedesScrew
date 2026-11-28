import cadquery as cq

PITCH = 20
RADIUS = 25

HEIGHT = 160

SHAFT_RADIUS = 3

WALL_THICKNESS = 1.5

TUBE_TOLERANCE = 0.2

SCREW_THICKNESS = 2

HANDLE_LENGTH = 40

wire = cq.Wire.makeHelix(
    pitch=PITCH,
    height=HEIGHT - 4,
    radius=RADIUS
)

helix = cq.Workplane(obj=wire)

screw = (
    cq.Workplane('XZ')
    .center(RADIUS/4, 0)
    .rect(RADIUS/2, SCREW_THICKNESS)
    .sweep(helix, isFrenet=True)
    .translate((0, 0, -SCREW_THICKNESS/2))
    .cut(
        cq.Workplane('XY')
        .cylinder(SCREW_THICKNESS + 0.001, RADIUS) 
        .translate((0, 0, -SCREW_THICKNESS/2))
    )
    .translate((0, 0, 2))
)

shaft = (
    cq.Workplane('XY')
    .cylinder(HEIGHT + HANDLE_LENGTH + 2 + 2, SHAFT_RADIUS)
    .translate((0, 0, (HEIGHT + HANDLE_LENGTH + 2 - 2)/2))
)

screw = screw.union(shaft)

tube = (
    cq.Workplane('XY')
    .circle(RADIUS/2 + TUBE_TOLERANCE)
    .circle(RADIUS/2 + WALL_THICKNESS)
    .extrude(HEIGHT)
)

stopper = (
    cq.Workplane('XY')
    .circle(SHAFT_RADIUS + 2)
    .extrude(2)
    .union(
        cq.Workplane('XY')
        .rect(2, RADIUS + WALL_THICKNESS)
        .extrude(2)
    )
    .union(
        cq.Workplane('XY')
        .rect(2, RADIUS + WALL_THICKNESS)
        .extrude(2)
        .rotate((0, 0, 0), (0, 0, 1), 90)
    )
    .cut(
        cq.Workplane('XY')
        .cylinder(4, SHAFT_RADIUS + 0.1)
    )
    .cut(
        cq.Workplane('XY')
        .circle(RADIUS/2 + TUBE_TOLERANCE)
        .circle(RADIUS/2 + WALL_THICKNESS)
        .extrude(4)
    )
)

tube = tube.union(stopper)

GREY = 'hsl(0, 0%, 50%)'
WHITE = 'hsl(0, 0%, 100%)'

show_object(tube, WHITE, 0.5)
show_object(screw, GREY)