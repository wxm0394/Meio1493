#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os, sys, struct, re

ONR_RES = '/home/wxm/项目/mb_migration/mod_port/Onin no Ran/Resource'
ONR_TEX = '/home/wxm/项目/mb_migration/mod_port/Onin no Ran/Textures'
GK_RES = '/home/wxm/GOG Games/Mount Blade Warband/game/Modules/gekokujo-1493/Resource'
GK_TEX = '/home/wxm/GOG Games/Mount Blade Warband/game/Modules/gekokujo-1493/Textures'
MEIO_RES = '/home/wxm/GOG Games/Mount Blade Warband/game/Modules/Meio1493/Resource'
MEIO_TEX = '/home/wxm/GOG Games/Mount Blade Warband/game/Modules/Meio1493/Textures'
NATIVE_RES = '/home/wxm/GOG Games/Mount Blade Warband/game/Resource'
NATIVE_TEX = '/home/wxm/GOG Games/Mount Blade Warband/game/Textures'

def parse_brf_materials_and_textures(brf_dir):
    materials = {} # lower -> (name, shader, diff_tex, brf_file)
    textures = {}  # lower -> (name, brf_file)
    for fname in sorted(os.listdir(brf_dir)):
        if not fname.endswith('.brf'): continue
        path = os.path.join(brf_dir, fname)
        with open(path, 'rb') as f:
            data = f.read()
        
        # textures
        t_idx = data.find(b'\x07\x00\x00\x00texture')
        if t_idx != -1:
            pos = t_idx + 11
            if pos + 4 <= len(data):
                cnt = struct.unpack('<I', data[pos:pos+4])[0]
                pos += 4
                for _ in range(cnt):
                    if pos + 4 > len(data): break
                    slen = struct.unpack('<I', data[pos:pos+4])[0]
                    pos += 4
                    tname = data[pos:pos+slen].decode('latin-1', errors='ignore')
                    pos += slen + 4
                    textures[tname.lower()] = (tname, fname)
        
        # materials
        m_idx = data.find(b'\x08\x00\x00\x00material')
        if m_idx != -1:
            pos = m_idx + 12
            if pos + 4 <= len(data):
                cnt = struct.unpack('<I', data[pos:pos+4])[0]
                pos += 4
                for _ in range(cnt):
                    if pos + 4 > len(data): break
                    slen = struct.unpack('<I', data[pos:pos+4])[0]
                    pos += 4
                    mname = data[pos:pos+slen].decode('latin-1', errors='ignore')
                    pos += slen + 4
                    if pos + 4 > len(data): break
                    shlen = struct.unpack('<I', data[pos:pos+4])[0]
                    pos += 4
                    shader = data[pos:pos+shlen].decode('latin-1', errors='ignore')
                    pos += shlen
                    if pos + 4 > len(data): break
                    dlen = struct.unpack('<I', data[pos:pos+4])[0]
                    pos += 4
                    diff_tex = data[pos:pos+dlen].decode('latin-1', errors='ignore')
                    pos += dlen
                    for _ in range(4):
                        if pos + 4 > len(data): break
                        xlen = struct.unpack('<I', data[pos:pos+4])[0]
                        pos += 4 + xlen
                    pos += 16
                    materials[mname.lower()] = (mname, shader, diff_tex, fname)
    return materials, textures

onr_mats, onr_texs = parse_brf_materials_and_textures(ONR_RES)
gk_mats, gk_texs = parse_brf_materials_and_textures(GK_RES)
all_mats = {**onr_mats, **gk_mats}

def find_mesh(mesh_name, dirs):
    target = struct.pack('<I', len(mesh_name)) + mesh_name.encode('latin-1')
    for bdir in dirs:
        for fname in sorted(os.listdir(bdir)):
            if not fname.endswith('.brf'): continue
            path = os.path.join(bdir, fname)
            with open(path, 'rb') as f:
                data = f.read()
            idx = 0
            while True:
                idx = data.find(target, idx)
                if idx == -1: break
                pos = idx + len(target) + 4
                if pos + 4 <= len(data):
                    mlen = struct.unpack('<I', data[pos:pos+4])[0]
                    pos += 4
                    if mlen < 64 and pos + mlen <= len(data):
                        mat_name = data[pos:pos+mlen].decode('latin-1', errors='ignore')
                        if all(c.isalnum() or c in '_- ' for c in mat_name):
                            return fname, mat_name
                idx += 1
    return None, None

print('Indexed materials:', len(all_mats))
