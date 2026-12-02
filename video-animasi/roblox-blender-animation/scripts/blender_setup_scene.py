# blender_setup_scene.py — set scene Blender untuk pipeline Roblox

# Cara pakai:
#   Blender > tab Scripting > Open > pilih file ini > Run Script
#   (atau taruh di Text Editor dan jalankan dari sana)
#
# Yang dilakukan:
#   1. Unit System = None, scale_length = 1.0, Rotation = Degrees
#      -> 1 unit Blender = 1 stud
#   2. Frame rate = 30
#   3. Frame start = 0 (lihat catatan di FRAME_START)
#   4. Semua pose bone di semua armature: rotation_mode = QUATERNION
#   5. Laporan ringkas apa yang diubah
#
# Ini menyetel scene, bukan memperbaiki rig. Validasi rig pakai blender_validate_rig.py.

import bpy

FPS_TARGET = 30

# Frame start 0, bukan 1, supaya cocok dengan tabel di
# docs/02-resep-animasi-teman.md (yang memakai frame 0 sebagai pose pertama).
# Yang penting bukan angka awalnya, tapi konsisten sepanjang project.
FRAME_START = 0


def set_units(scene):
    # "NONE" bikin 1 unit Blender dibaca sebagai 1 unit tanpa konversi.
    # scale_length = 1.0 memastikan tidak ada faktor tersembunyi.
    scene.unit_settings.system = "NONE"
    scene.unit_settings.length_unit = "METERS"
    scene.unit_settings.scale_length = 1.0

    # Dokumentasi Roblox meminta Rotation = Degrees. Di API namanya
    # unit_settings.system_rotation. Ada di semua Blender 2.8+, tapi dibungkus
    # hasattr supaya script tidak mati di build yang tidak memilikinya.
    if hasattr(scene.unit_settings, "system_rotation"):
        scene.unit_settings.system_rotation = "DEGREES"


def set_fps(scene):
    scene.render.fps = FPS_TARGET
    scene.render.fps_base = 1.0
    scene.frame_start = FRAME_START
    # frame_end sengaja tidak diubah: itu milik masing-masing animasi. Script audit
    # akan melaporkan kalau scene memotong action.


def set_bone_rotation_mode():
    changed = []
    for obj in bpy.data.objects:
        if obj.type == "ARMATURE":
            for bone in obj.pose.bones:
                if bone.rotation_mode != "QUATERNION":
                    bone.rotation_mode = "QUATERNION"
                    changed.append(bone.name)
    return changed


def main():
    scene = bpy.context.scene
    before_fps = scene.render.fps
    before_system = scene.unit_settings.system

    set_units(scene)
    set_fps(scene)
    changed_bones = set_bone_rotation_mode()

    print("[roblox_setup_scene] selesai:")
    print(f"  unit system : {before_system} -> NONE")
    print(f"  fps         : {before_fps} -> {scene.render.fps}")
    print(f"  frame start : {scene.frame_start}")
    print(f"  bone        : {len(changed_bones)} diubah ke QUATERNION")
    if changed_bones:
        for name in changed_bones[:10]:
            print(f"    - {name}")
        if len(changed_bones) > 10:
            print(f"    ... dan {len(changed_bones) - 10} lainnya")


main()
