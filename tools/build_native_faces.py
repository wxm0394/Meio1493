import os
import shutil
import struct

MOD_DIR = "/home/wxm/GOG Games/Mount Blade Warband/game/Modules/Meio1493"
HAN_DIR = "/home/wxm/GOG Games/Gloria Sinica Han Xiongnu Wars/Textures"
BRF_PATH = os.path.join(MOD_DIR, "Resource", "diverse_female_faces.brf")
TEX_DIR = os.path.join(MOD_DIR, "Textures")

# Texture sources (we will copy these)
FACES_TO_COPY = [
    # Gekokujo (also in Han folder)
    "player_woman_face_1.dds",
    "player_woman_face_1_aged.dds",
    "player_woman_face_1_old.dds",
    "player_woman_face_2.dds",
    "player_woman_face_2_aged.dds",
    "player_woman_face_3.dds",
    "player_woman_face_4.dds",
    # Han Xiongnu
    "woman_face_aisa01.dds",
    "woman_face_aisa01_aged.dds",
    "woman_face_aisa02.dds",
    "woman_face_aisa02_aged.dds",
    "woman_face_aisa03.dds",
    "woman_face_aisa03_aged.dds",
    "woman_face_aisa04.dds",
    "woman_face_aisa04_aged.dds"
]

def copy_textures():
    print("Copying textures...")
    for f in FACES_TO_COPY:
        src = os.path.join(HAN_DIR, f)
        dst = os.path.join(TEX_DIR, f)
        if os.path.exists(src):
            shutil.copy2(src, dst)
            print(f"Copied {f}")
        else:
            print(f"WARNING: Missing {src}")

def write_brf():
    print("Generating BRF...")
    
    base_mats = [
        "player_woman_face_1",
        "player_woman_face_2",
        "player_woman_face_3",
        "player_woman_face_4",
        "woman_face_aisa01",
        "woman_face_aisa02",
        "woman_face_aisa03",
        "woman_face_aisa04"
    ]
    
    with open(BRF_PATH, "wb") as out:
        # Header: "rfver 1\0" = 8 bytes
        out.write(b"rfver \x01\x00\x00\x00")
        
        # Write Textures
        for f in FACES_TO_COPY:
            out.write(struct.pack("<I", 7)) # tag len
            out.write(b"texture")
            
            tex_name = f
            out.write(struct.pack("<I", len(tex_name)))
            out.write(tex_name.encode('utf-8'))
            
            out.write(struct.pack("<I", 0)) # flags
            out.write(struct.pack("<I", 0)) # unknown
        
        # Write Materials
        for mat in base_mats:
            out.write(struct.pack("<I", 8)) # tag len
            out.write(b"material")
            
            mat_name = mat
            out.write(struct.pack("<I", len(mat_name)))
            out.write(mat_name.encode('utf-8'))
            
            # flags
            out.write(struct.pack("<I", 0x00000000))
            
            # shader (agent_shader_face)
            shader = b"agent_shader_face"
            out.write(struct.pack("<I", len(shader)))
            out.write(shader)
            
            # diffuse texture
            tex_name = mat + ".dds"
            out.write(struct.pack("<I", len(tex_name)))
            out.write(tex_name.encode('utf-8'))
            
            out.write(struct.pack("<I", 4)); out.write(b"none") # envmap
            out.write(struct.pack("<I", 4)); out.write(b"none") # normal
            out.write(struct.pack("<I", 4)); out.write(b"none") # spec
            
            out.write(struct.pack("<I", 4)); out.write(struct.pack("<f", 15.0)) # spec_power
            out.write(struct.pack("<I", 4)); out.write(struct.pack("<f", 0.05)) # spec_amount
            out.write(struct.pack("<I", 4)); out.write(struct.pack("<f", 1.0)) # coeff 3
            out.write(struct.pack("<I", 4)); out.write(struct.pack("<f", 0.0)) # coeff 4
            
            out.write(struct.pack("<I", 0)) # extra count
        
        # EOF tag
        out.write(struct.pack("<I", 3))
        out.write(b"eof")

def update_module_ini():
    ini_path = os.path.join(MOD_DIR, "module.ini")
    with open(ini_path, "r") as f:
        content = f.read()
    
    if "load_mod_resource = diverse_female_faces" not in content:
        content = content.replace("load_mod_resource = gk_gekokujo_faces", 
                                  "load_mod_resource = gk_gekokujo_faces\nload_mod_resource = diverse_female_faces")
        with open(ini_path, "w") as f:
            f.write(content)
        print("Updated module.ini")

if __name__ == "__main__":
    copy_textures()
    write_brf()
    update_module_ini()
    print("Done building resources.")
