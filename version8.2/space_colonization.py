# I have to forward declare this class if I want to declare types and stuff.
BranchNode = None

# Attractors are points that the trees branches will grow towards.
# The distribution of attractors will greatly affect the look of the tree.
class Attractor:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.dead = False

    # "pull" the nearest branch node towards self
    # because branches grow towards attractors
    def pull_nearest_node(self, branch_nodes: [BranchNode], kill_distance: float):
        if self.dead == True:
            return
        nearest_node = None
        nearest_distance = 0
        for node in branch_nodes:
            # pythagoras theorem
            distance = (
                (node.x - self.x)**2 + (node.y - self.y)**2
            )**0.5
            if distance < nearest_distance or nearest_node == None:
                nearest_node = node
                nearest_distance = distance
        if nearest_distance < kill_distance:
            self.dead = True
            return
        nearest_node.pulling_attractors.append(self)

# Branch nodes are points on the branches of the tree.
# They are part of the space colonization algorithm.
class BranchNode:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y
        self.volume = 1
        self.pulling_attractors = []
        self.attraction = (0.0, 0.0)
    # call this function to "pull" the node towards an attractor
    def pull(self, attractor: Attractor):
        self.pulling_attractor.append(attractor)
    # create a new branch node if self feels so inclined
    def grow(self, pull_coefficient: float, pull_exponent: float) -> BranchNode:
        if len(self.pulling_attractors) == 0:
            return None
        for attractor in self.pulling_attractors:
            distance = (
                (self.x - attractor.x)**2 + (self.y - attractor.y)**2
            )**0.5
            #if attractor.dead == True:
            #    return None
            pull_force = pull_coefficient / distance ** pull_exponent
            pull_attraction = (
                (attractor.x - self.x) * pull_force,
                (attractor.y - self.y) * pull_force
            )
            self.attraction = (
                self.attraction[0] + pull_attraction[0],
                self.attraction[1] + pull_attraction[1]
            )
        if self.attraction[0] == 0 and self.attraction[1] == 0:
            return None
        # normalize attraction
        attraction_magnitude = (
            self.attraction[0]**2 + self.attraction[1]**2
        )**0.5
        self.attraction = (
            self.attraction[0] / attraction_magnitude,
            self.attraction[1] / attraction_magnitude
        )
        new_node = BranchNode(self.x + self.attraction[0], self.y + self.attraction[1])
        new_node.attraction = (self.attraction[0], self.attraction[1])
        self.pulling_attractors.clear()
        return new_node

class SpaceColonizer:
    def __init__(
        self,
        attractors: [Attractor],
        initial_branch_nodes: [BranchNode],
        branch_node_spacing: float,
        kill_distance: float,
        pull_coefficient: float,
        pull_exponent: float,
    ):
        self.attractors = attractors
        self.active_branch_nodes = initial_branch_nodes
        self.inactive_branch_nodes = []
        self.branch_node_spacing = branch_node_spacing
        self.kill_distance = kill_distance
        self.pull_coefficient = pull_coefficient
        self.pull_exponent = pull_exponent

    def grow_next(self):
        for attractor in self.attractors:
            attractor.pull_nearest_node(self.active_branch_nodes, self.kill_distance)
        for node in self.active_branch_nodes.copy():
            new_node = node.grow(self.pull_coefficient, self.pull_exponent)
            if new_node == None:
                # if this node does not grow now, then it will never grow again
                self.inactive_branch_nodes.append(node)
                self.active_branch_nodes.remove(node)
            else:
                self.active_branch_nodes.append(new_node)

    def grow_all(self):
        while len(self.active_branch_nodes) > 0:
            self.grow_next()
        return self.inactive_branch_nodes
