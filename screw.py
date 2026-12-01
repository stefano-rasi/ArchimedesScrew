import cadquery as cq

class ArchimedesScrew:
    CUT_MARGIN = 0.001

    HELIX_PITCH = 20

    TUBE_LENGTH = 160

    HANDLE_LENGTH = 40

    WALL_THICKNESS = 1.5

    SHAFT_DIAMETER = 6
    SHAFT_EXTENSION = 2

    BLADE_MARGIN = 2
    BLADE_DIAMETER = 25
    BLADE_THICKNESS = 2

    TUBE_CLEARANCE = 0.2
    SHAFT_CLEARANCE = 0.1

    STOPPER_HUB_WALL = 2
    STOPPER_THICKNESS = 2
    STOPPER_ARM_WIDTH = 2

    def __init__(self):
        self.blade_radius = self.BLADE_DIAMETER/2
        self.blade_length = self.TUBE_LENGTH - self.BLADE_MARGIN*2

        self.helix_radius = self.BLADE_DIAMETER

        self.shaft_radius = self.SHAFT_DIAMETER/2
        self.shaft_length = self.TUBE_LENGTH + self.HANDLE_LENGTH + self.SHAFT_EXTENSION*2

        self.tube_inner_radius = self.blade_radius + self.TUBE_CLEARANCE
        self.tube_outer_radius = self.blade_radius + self.WALL_THICKNESS

        self.stopper_hub_radius = self.shaft_radius + self.STOPPER_HUB_WALL
        self.stopper_hole_radius = self.shaft_radius + self.SHAFT_CLEARANCE

        self.stopper_arm_length = self.tube_inner_radius + self.tube_outer_radius

    def pipe(self, outer_radius, inner_radius, height):
        return cq.Workplane('XY').circle(outer_radius).circle(inner_radius).extrude(height)

    def blade(self):
        helix = cq.Wire.makeHelix(
            pitch=self.HELIX_PITCH,
            height=self.blade_length,
            radius=self.helix_radius
        )

        return (
            cq.Workplane('XZ')
            .center(self.blade_radius/2, 0)
            .rect(self.blade_radius, self.BLADE_THICKNESS)
            .sweep(cq.Workplane(obj=helix), isFrenet=True)
            .translate((0, 0, -self.BLADE_THICKNESS/2))
            .cut(cq.Workplane('XY').cylinder(self.BLADE_THICKNESS + self.CUT_MARGIN, self.helix_radius).translate((0, 0, -self.BLADE_THICKNESS/2)))
            .translate((0, 0, self.BLADE_MARGIN))
        )

    def shaft(self):
        return (
            cq.Workplane('XY')
            .circle(self.shaft_radius)
            .extrude(self.shaft_length)
            .translate((0, 0, -self.SHAFT_EXTENSION))
        )

    def stopper(self):
        arm = cq.Workplane('XY').rect(self.STOPPER_ARM_WIDTH, self.stopper_arm_length).extrude(self.STOPPER_THICKNESS)

        return (
            cq.Workplane('XY')
            .circle(self.stopper_hub_radius)
            .extrude(self.STOPPER_THICKNESS)
            .union(arm)
            .union(arm.rotate((0, 0, 0), (0, 0, 1), 90))
            .cut(cq.Workplane('XY').circle(self.stopper_hole_radius).extrude(self.STOPPER_THICKNESS))
        )

    def screw(self):
        return self.blade().union(self.shaft())

    def tube(self):
        return self.pipe(self.tube_outer_radius, self.tube_inner_radius, self.TUBE_LENGTH).union(self.stopper())

GREY = 'hsl(0, 0%, 50%)'
WHITE = 'hsl(0, 0%, 100%)'

TUBE_OPACITY = 0.5

archimedes_screw = ArchimedesScrew()

show_object(archimedes_screw.tube(), WHITE, TUBE_OPACITY)
show_object(archimedes_screw.screw(), GREY)
