from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController

app = Ursina()


dirt_texture = load_texture('dirt.jpg')

class Voxel(Button):
    def __init__(self, position=(0,0,0), texture_img=dirt_texture, color_val=color.white):
        super().__init__(
            parent=scene,
            position=position,
            model='cube',
            origin_y=0.5,
            texture=texture_img,   
            color=color_val,
            highlight_color=color.lime
        )


for z in range(10):
    for x in range(10):
        voxel = Voxel(position=(x, 0, z))

def input(key):
    if key == 'left mouse down':
        hit_info = raycast(camera.world_position, camera.forward, distance=5)
        if hit_info.hit:
            Voxel(position=hit_info.entity.position + hit_info.normal, color_val=color.lime)
        
    if key == 'right mouse down' and mouse.hovered_entity:
        destroy(mouse.hovered_entity)

    if key == 'escape':
        application.quit()

player = FirstPersonController()
app.run()
