import math
obj_count = -1
mob_count = -1
ets = []
trs = []

class world:
    def __init__(self):
        pass
    def CreateTerrain(self,shape,type):
        obj_count+=1
        trs.append(obj_count)
        return(terrain(shape,type,obj_count))
        pass
    def CreateEntity(self,shape,type):
        obj_count+=1
        trs.append(obj_count)
        return(entity(shape,type,obj_count))

class terrain:
    def __init__(self,shape,type,num):
        self.shape = shape
        self.type = type
        self.number = num
        pass

class mob:
    def __init__(self,size,pos,type):
        width,height = size
        x,y,rot = pos
        width+=x
        height+=y
        p1 = (x,y)
        p2 = (width,y)
        p3 = (width,height)
        p4 = (x,height)
        
        # Calculate center for rotation
        cx = (x + width) / 2
        cy = (y + height) / 2
        
        # Apply rotation to each point
        rad = math.radians(rot)
        cos_r = math.cos(rad)
        sin_r = math.sin(rad)
        
        def rotate_point(px, py):
            px -= cx
            py -= cy
            new_x = px * cos_r - py * sin_r + cx
            new_y = px * sin_r + py * cos_r + cy
            return (new_x, new_y)
        
        p1 = rotate_point(p1[0], p1[1])
        p2 = rotate_point(p2[0], p2[1])
        p3 = rotate_point(p3[0], p3[1])
        p4 = rotate_point(p4[0], p4[1])
        
        self.shape = [p1, p2, p3, p4]
        self.type = type
        self.number = num
        self.rotation = rot
        pass

class entity:
    def __init__(self,shape,type,num):
        self.shape = shape
        self.type = type
        self.number = num
        pass
