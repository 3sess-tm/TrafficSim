#This will be a Script to create and manage a world for usecases like VIdeogames or Simulations
#You will be able to create to types of objects: Terrain and Entity
#The Terrain class has the following attributes: pos (a tuple of tuples of x,y coordinates to create polygons), type (a string indicating the type of terrain, e.g., "forest", "desert", "mountain"; it is not of interest, wich type of terrain it is, but you can check for entitys being on a sudden type of terrain), number (an integer identifier for the terrain)
#Entitys will have Methods to move, while Terrain can't move

import math

class Terrain:
    def __init__(self, pos, type, number):
        self.pos = pos
        self.type = type
        self.number = number
    
    def get_bounds(self):
        """Returns the bounding box (min_x, min_y, max_x, max_y) of the terrain polygon"""
        x_coords = [point[0] for point in self.pos]
        y_coords = [point[1] for point in self.pos]
        return (min(x_coords), min(y_coords), max(x_coords), max(y_coords))
    
    def point_in_polygon(self, point):
        """Check if a point (x, y) is inside this terrain polygon using ray casting algorithm"""
        x, y = point
        n = len(self.pos)
        inside = False
        
        p1x, p1y = self.pos[0]
        for i in range(1, n + 1):
            p2x, p2y = self.pos[i % n]
            if y > min(p1y, p2y):
                if y <= max(p1y, p2y):
                    if x <= max(p1x, p2x):
                        if p1y != p2y:
                            xinters = (y - p1y) * (p2x - p1x) / (p2y - p1y) + p1x
                        if p1x == p2x or x <= xinters:
                            inside = not inside
            p1x, p1y = p2x, p2y
        return inside
    
    def __repr__(self):
        return f"Terrain(type={self.type}, number={self.number})"


class Entity:
    def __init__(self, pos, type, number):
        x, y, rot = pos
        self.pos = (x, y)
        self.rot = rot  # rotation in degrees
        self.type = type
        self.number = number
    
    def move(self, dx, dy):
        """Move entity by (dx, dy)"""
        x, y = self.pos
        self.pos = (x + dx, y + dy)
    
    def move_forward(self, distance):
        """Move entity forward in the direction of its rotation"""
        rad = math.radians(self.rot)
        dx = distance * math.cos(rad)
        dy = distance * math.sin(rad)
        self.move(dx, dy)
    
    def rotate(self, angle):
        """Rotate entity by angle (in degrees)"""
        self.rot = (self.rot + angle) % 360
    
    def set_rotation(self, angle):
        """Set absolute rotation"""
        self.rot = angle % 360
    
    def get_distance_to(self, other):
        """Calculate distance to another entity or point"""
        if isinstance(other, Entity):
            other_pos = other.pos
        else:
            other_pos = other
        
        dx = self.pos[0] - other_pos[0]
        dy = self.pos[1] - other_pos[1]
        return math.sqrt(dx**2 + dy**2)
    
    def __repr__(self):
        return f"Entity(type={self.type}, pos={self.pos}, rot={self.rot}, number={self.number})"


class World:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.terrains = {}  # {number: Terrain}
        self.entities = {}  # {number: Entity}
        self.terrain_counter = 0
        self.entity_counter = 0
    
    def add_terrain(self, pos, terrain_type):
        """Add terrain to the world. Returns terrain number"""
        terrain = Terrain(pos, terrain_type, self.terrain_counter)
        self.terrains[self.terrain_counter] = terrain
        self.terrain_counter += 1
        return terrain.number
    
    def add_entity(self, pos, entity_type):
        """Add entity to the world. Returns entity number"""
        entity = Entity(pos, entity_type, self.entity_counter)
        self.entities[self.entity_counter] = entity
        self.entity_counter += 1
        return entity.number
    
    def remove_terrain(self, number):
        """Remove terrain by number"""
        if number in self.terrains:
            del self.terrains[number]
            return True
        return False
    
    def remove_entity(self, number):
        """Remove entity by number"""
        if number in self.entities:
            del self.entities[number]
            return True
        return False
    
    def get_terrain(self, number):
        """Get terrain by number"""
        return self.terrains.get(number)
    
    def get_entity(self, number):
        """Get entity by number"""
        return self.entities.get(number)
    
    def get_terrain_at_point(self, point):
        """Find which terrain (if any) contains the given point"""
        for terrain in self.terrains.values():
            if terrain.point_in_polygon(point):
                return terrain
        return None
    
    def get_entities_in_radius(self, center, radius):
        """Get all entities within radius of center point"""
        result = []
        for entity in self.entities.values():
            distance = math.sqrt((entity.pos[0] - center[0])**2 + (entity.pos[1] - center[1])**2)
            if distance <= radius:
                result.append(entity)
        return result
    
    def is_in_bounds(self, point):
        """Check if point is within world bounds"""
        x, y = point
        return 0 <= x <= self.width and 0 <= y <= self.height
    
    def __repr__(self):
        return f"World({self.width}x{self.height}, {len(self.terrains)} terrains, {len(self.entities)} entities)"