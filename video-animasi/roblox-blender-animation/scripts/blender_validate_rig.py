# blender_validate_rig.py — cek rig sebelum dianimasikan

# Cara pakai: Blender > Scripting > jalankan file ini. Hasilnya di System Console
# (Window > Toggle System Console).
#
# Yang diperiksa:
#   1. Ada berapa armature dan mesh
#   2. Bone dengan nama yang TIDAK cocok dengan konvensi R15 (atau R6)
#   3. Apakah 15 bone R15 lengkap
#   4. Hierarchy: jumlah bone root dan namanya
#   5. Root bone di (0,0,0) — wajib untuk jalur avatar FBX; untuk rig hasil export
#      Studio (HumanoidRootPart) hanya dilaporkan sebagai info
#   6. Transform objek armature: location 0, rotation 0, scale 1
#   7. Rest pose bersih (dilewati kalau armature punya action aktif)
#   8. Vertex group kosong (mesh tidak terikat ke bone mana pun) — catatan: pada
#      rig R15 yang benar, tiap mesh membawa 15 group dan hanya memakai satu, itu wajar
#   9. Vertex dengan lebih dari 4 bone influence
#  10. Nama vertex group yang dipakai tapi bukan nama bone di armature ini — typo
#      nama bone adalah penyebab #1 "bagian tubuh diam tanpa error apa pun"
#
# Catatan: bone.matrix_local di Blender TIDAK identity pada rig normal — sumbu Y
# bone selalu mengarah sepanjang bone. Jadi "rotasi 0" tidak bisa diperiksa dari
# matrix bone; yang relevan adalah transform objek dan pose (matrix_basis).
#
# Konvensi nama yang dicek:
#   - R15 (nama part, tanpa spasi): UpperTorso, LeftLowerArm, dst.
#   - R6  (nama part, dengan spasi): Torso, Left Arm, dst.
#   - Jalur avatar FBX: Root, HumanoidRootNode, lalu nama part R15
#
# Script ini HANYA melaporkan. Ia tidak mengubah apa pun.

import bpy
import math
from mathutils import Vector

R15_BONES = {
    "LowerTorso", "UpperTorso", "Head",
    "LeftUpperArm", "LeftLowerArm", "LeftHand",
    "RightUpperArm", "RightLowerArm", "RightHand",
    "LeftUpperLeg", "LeftLowerLeg", "LeftFoot",
    "RightUpperLeg", "RightLowerLeg", "RightFoot",
}
R6_BONES = {
    "Torso", "Head",
    "Left Arm", "Right Arm", "Left Leg", "Right Leg",
}
# Root bone yang sah, tergantung jalur transport:
#   - HumanoidRootPart            : rig game (Den_S / RBXMonkey)
#   - Root / HumanoidRootNode     : jalur avatar FBX
ROOT_CANDIDATES = {"HumanoidRootPart", "Root", "HumanoidRootNode"}

# Nama bone yang sah tapi bukan bagian dari 15 part (root dan node perantara).
AVATAR_EXTRA = ROOT_CANDIDATES

THRESHOLD = 1e-4


def report(msg, indent=0):
    print("  " * indent + msg)


def check_bone_names(armature):
    names = {bone.name for bone in armature.data.bones}

    r15_found = names & R15_BONES
    r6_found = names & R6_BONES
    unknown = names - R15_BONES - R6_BONES - AVATAR_EXTRA

    if len(r15_found) >= 10:
        report(f"[ok] rig terdeteksi R15 ({len(r15_found)} bone standar)")
        style = "R15"
    elif len(r6_found) >= 4:
        report(f"[ok] rig terdeteksi R6 ({len(r6_found)} bone standar)")
        style = "R6"
    else:
        report("[!!] rig tidak terdeteksi sebagai R15 atau R6 yang standar")
        style = "unknown"

    if unknown:
        report(f"[!!] {len(unknown)} bone dengan nama di luar konvensi:", 1)
        for name in sorted(unknown):
            report(f"- {name}", 2)
        report("(kalau ini rig custom, abaikan. Kalau ini rig R15, ini akan", 2)
        report("  membuat bagian tubuh tidak beranimasi tanpa error apa pun.)", 2)
    else:
        report("[ok] semua nama bone sesuai konvensi", 1)

    if style == "R15":
        missing = R15_BONES - names
        if missing:
            report(f"[!!] bone R15 yang hilang: {sorted(missing)}", 1)
        else:
            report("[ok] 15 bone R15 lengkap", 1)

    return style, names


def check_hierarchy(armature):
    roots = [bone for bone in armature.data.bones if bone.parent is None]
    if len(roots) != 1:
        report(f"[!!] ada {len(roots)} bone root. Rig Roblox harus punya tepat satu root.")
        for bone in roots:
            report(f"- root: {bone.name}", 1)
        return roots
    report(f"[ok] satu bone root: {roots[0].name}")
    root = roots[0]
    if root.name not in ROOT_CANDIDATES:
        report(f"[!!] root bernama '{root.name}', di luar daftar {sorted(ROOT_CANDIDATES)}", 1)
    return roots


def check_root_position(armature, roots):
    origin = Vector((0.0, 0.0, 0.0))
    for bone in roots:
        loc = bone.head_local
        if (loc - origin).length <= THRESHOLD:
            report(f"[ok] root '{bone.name}' di origin")
            continue

        shown = tuple(round(v, 4) for v in loc)
        if bone.name == "HumanoidRootPart":
            # Rig game: HRP bisa berada di ketinggian pinggul relatif ke objek.
            # Ini bukan kesalahan selama konsisten dan animasinya dibuat di rig itu.
            report(f"[~] root '{bone.name}' di {shown}, bukan origin")
            report("     (wajar untuk rig hasil export Studio; pastikan modelnya juga", 1)
            report("      di posisi yang sama saat animasi dipakai)", 1)
        else:
            # Jalur avatar FBX: spesifikasi Roblox mewajibkan root di 0,0,0.
            report(f"[!!] root '{bone.name}' tidak di (0,0,0): {shown}")
            report("     (Edit Mode > pilih bone > G > ketik 0,0,0)", 1)


def rotation_angle(quat):
    # Quaternion dengan w negatif mewakili rotasi yang sama tapi .angle bisa
    # mendekati 2*pi. Normalkan dulu supaya tidak ada alarm palsu.
    return min(abs(quat.angle), abs(2.0 * math.pi - abs(quat.angle)))


def check_object_transform(armature):
    # Di Blender, bone.matrix_local memang TIDAK identity (sumbu Y bone selalu
    # mengarah sepanjang bone), jadi matrix itu tidak bisa dipakai untuk cek
    # "rotasi harus 0". Yang harus bersih adalah transform objek armature-nya
    # dan transform pose (matrix_basis) setiap bone di rest pose.
    obj_loc, obj_rot, obj_scale = armature.matrix_world.decompose()

    if obj_loc.length > THRESHOLD:
        report(f"[!!] objek armature tidak di origin: {tuple(round(v, 4) for v in obj_loc)}")
        report("     (Object > Apply > Location)", 1)
    else:
        report("[ok] objek armature di origin")

    if rotation_angle(obj_rot) > THRESHOLD:
        report(f"[!!] objek armature punya rotation {round(rotation_angle(obj_rot), 4)} rad")
        report("     (Object > Apply > Rotation)", 1)
    else:
        report("[ok] objek armature rotation = 0")

    if any(abs(v - 1.0) > THRESHOLD for v in obj_scale):
        report(f"[!!] objek armature punya scale {tuple(round(v, 4) for v in obj_scale)}")
        report("     (Object > Apply > Scale; ini sumber umum 'karakter raksasa')", 1)
    else:
        report("[ok] objek armature scale = 1")


def check_pose_rest(armature):
    # Kalau ada action aktif, pose bone memang terisi oleh animasi. Pemeriksaan ini
    # hanya berarti pada rig yang belum dianimasikan.
    has_action = bool(armature.animation_data and armature.animation_data.action)
    if has_action:
        report("[--] rest pose dilewati (armature punya action aktif)")
        return

    dirty = []
    for pose_bone in armature.pose.bones:
        loc, rot, scale = pose_bone.matrix_basis.decompose()
        if (loc.length > THRESHOLD
                or rotation_angle(rot) > THRESHOLD
                or any(abs(v - 1.0) > THRESHOLD for v in scale)):
            dirty.append(pose_bone.name)

    if dirty:
        report(f"[!!] {len(dirty)} bone punya pose tersisa (bukan rest pose): {dirty[:5]}")
        report("     (Pose Mode > Select All > Alt+G, Alt+R, Alt+S)", 1)
        report("     (Animasi harus diekspor dari rest pose yang bersih.)", 1)
    else:
        report("[ok] semua bone dalam rest pose")


def check_vertex_groups(mesh_obj, bone_names):
    # Satu pass saja: loop per-group x per-vertex terlalu lambat untuk mesh besar.
    #
    # Catatan penting: pada rig R15 yang benar, tiap mesh membawa 15 vertex group
    # tapi hanya memakai satu (miliknya sendiri). Jadi "ada group kosong" itu
    # NORMAL dan tidak boleh dilaporkan sebagai masalah. Yang bermasalah adalah mesh
    # yang tidak punya influence sama sekali — bagian tubuh itu akan diam total.
    group_names = [g.name for g in mesh_obj.vertex_groups]
    used_indices = set()
    over_influenced = []

    for vertex in mesh_obj.data.vertices:
        active = [g for g in vertex.groups if g.weight > 0.001]
        used_indices.update(g.group for g in active)
        if len(active) > 4:
            over_influenced.append((vertex.index, len(active)))

    if not group_names:
        report(f"[!!] {mesh_obj.name}: tidak punya vertex group sama sekali")
        report("     (mesh ini tidak akan ikut bergerak dengan rig)", 1)
        return

    if not used_indices:
        report(f"[!!] {mesh_obj.name}: tidak ada vertex yang punya influence")
        report("     (Assign vertex ke bone lewat Object Data > Vertex Groups)", 1)
        return

    # Nama group yang tidak punya pasangan bone: weight-nya tidak menggerakkan apa
    # pun. Untuk bagian tubuh yang kaku, artinya bagian itu diam total — persis
    # gejala "animasi hilang separuh", tanpa satu pun error.
    unmatched = sorted(
        group_names[index]
        for index in used_indices
        if index < len(group_names) and group_names[index] not in bone_names
    )
    if unmatched:
        report(f"[!!] {mesh_obj.name}: influence ke nama yang bukan bone: "
               f"{unmatched[:5]}")
        report("     (typo nama bone = bagian tubuh itu diam, tanpa error apa pun)", 1)

    if over_influenced:
        report(f"[!!] {mesh_obj.name}: {len(over_influenced)} vertex dengan >4 bone")
        report(f"     contoh vertex: {over_influenced[:5]}", 1)
        report("     (Roblox memotong jadi 4; hasilnya bisa patah.)", 1)
    elif not unmatched:
        report(f"[ok] {mesh_obj.name}: influence bersih "
               f"({len(used_indices)} dari {len(group_names)} group dipakai)")


def uses_armature(mesh_obj, armature):
    # Mesh bisa terikat lewat parent, lewat Armature modifier, atau keduanya.
    # Yang penting: modifier-nya ada, kalau tidak mesh tidak akan ikut beranimasi.
    if mesh_obj.parent == armature:
        return True
    for modifier in mesh_obj.modifiers:
        if modifier.type == "ARMATURE" and modifier.object == armature:
            return True
    return False


def main():
    armatures = [obj for obj in bpy.data.objects if obj.type == "ARMATURE"]
    meshes = [obj for obj in bpy.data.objects if obj.type == "MESH"]

    print("=== blender_validate_rig ===")
    print(f"armature: {len(armatures)}, mesh: {len(meshes)}")

    if not armatures:
        print("[!!] tidak ada armature di scene ini.")
        return

    for armature in armatures:
        print()
        print(f"--- {armature.name} ---")
        style, bone_names = check_bone_names(armature)
        print(f"style: {style}")
        roots = check_hierarchy(armature)
        check_root_position(armature, roots)
        check_object_transform(armature)
        check_pose_rest(armature)

        bound = [mesh_obj for mesh_obj in meshes if uses_armature(mesh_obj, armature)]
        if not bound:
            report("[!!] tidak ada mesh yang terikat ke armature ini")
            report("     (mesh tidak akan bergerak; cek parent atau Armature modifier)", 1)
        for mesh_obj in bound:
            check_vertex_groups(mesh_obj, bone_names)

    print()
    print("=== selesai ===")
    print("Semua baris [!!] harus dijelaskan atau diperbaiki sebelum ekspor.")


main()
