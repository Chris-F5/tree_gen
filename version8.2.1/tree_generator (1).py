from config import Config
from image import Image
from pattern import RectPattern
from attractor_gen import CircleAttractorGen
from space_colonization import SpaceColonizer, BranchNode, Attractor


CONFIG_SPEC = {
    "DEBUG": int,
    "image_width": int,
    "image_height": int,
    "attractor_count": int,
    "attractor_radius": float,
    "attractor_center_x": int,
    "attractor_center_y": int,
    "tree_base_x": int,
    "tree_base_y": int,
    "space_colonization_node_spacing": float,
    "space_colonization_node_kill_distance": float,
    "space_colonization_attractor_pull_coefficient": float,
    "space_colonization_attractor_pull_exponent": float
}

class TreeGenerator:
    def __init__(self):
        self.config = None
        self.attractors = None
        self.branch_nodes = None
        self.image = None
    def load_config(self, config_file_name: str):
        self.config = Config(CONFIG_SPEC)
        self.config.read_config_file(config_file_name)
        config_complete = self.config.is_config_complete()
        if config_complete[0] == False:
            print("config file '" + str(config_file_name) + "' is incomplete: " + str(config_complete[1]) + "'")
            self.config = None
            return False
        return True
    def generate_attractors(self, seed: int):
        if self.config == None:
            print("load a config before generating attractors")
            return
        
        attractor_gen = CircleAttractorGen(
            self.config.get("attractor_count"),
            self.config.get("attractor_center_x"),
            self.config.get("attractor_center_y"),
            self.config.get("attractor_radius"))
        self.attractors = attractor_gen.generate_attractors(seed)
    def generate_branch_nodes(self):
        # there is no seed because space colonization is deterministic

        if self.config == None:
            print("load a config before generating branch nodes")
            return
        if self.attractors == None:
            print("generate attractors before branch nodes")
            return

        # the first node is the base of the tree
        initial_branch_nodes = [BranchNode(
            self.config.get("tree_base_x"),
            self.config.get("tree_base_y"))]

        # create the space colonizer
        space_colonizer = SpaceColonizer(
            self.attractors,
            initial_branch_nodes,
            self.config.get("space_colonization_node_spacing"),
            self.config.get("space_colonization_node_kill_distance"),
            self.config.get("space_colonization_attractor_pull_coefficient"),
            self.config.get("space_colonization_attractor_pull_exponent"))

        # use the space colonizer to grow the tree branch nodes
        self.branch_nodes = space_colonizer.grow_all()
    def draw_tree(self):
        if self.config == None:
            print("load a config before drawing tree")
            return
        if self.attractors == None:
            print("generate attractors before drawing tree")
            return
        if self.branch_nodes == None:
            print("generate branch nodes before drawing tree")
            return

        attractor_pattern = RectPattern((255, 0, 0), 1, 1)
        live_attractor_pattern = RectPattern((0, 0, 255), 1, 1)
        branch_pattern = RectPattern((0, 255, 0), 1, 1)
        
        self.image = Image(self.config.get("image_width"), self.config.get("image_height"), 0)
        if self.config.get("DEBUG") == 1:
            for branch_node in self.branch_nodes:
                branch_pattern.invoke(self.image, branch_node.x, branch_node.y, 10000)
            for attractor in self.attractors:
                if attractor.dead:
                    attractor_pattern.invoke(self.image, attractor.x, attractor.y, 20000)
                else:
                    live_attractor_pattern.invoke(self.image, attractor.x, attractor.y, 2)
    def save_image(self, file_name):
        self.image.write_to_bitmap(file_name)

