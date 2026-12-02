# blender_audit_action.py — cek animasi sebelum ekspor

# Cara pakai: Blender > Scripting > jalankan file ini. Hasilnya di System Console.
#
# Yang diperiksa pada action aktif dari armature yang aktif:
#   1. Frame range action vs scene (scene tidak boleh memotong action)
#   2. Scene fps harus 30
#   3. Kepadatan keyframe per bone
#   4. Loop seam: nilai di frame awal vs frame akhir, per channel
#   5. Root bone bergerak (dilarang). Channel lokasi yang statis tidak dianggap
#      masalah — banyak exporter menulisnya dan nilainya nol
#   6. Kombinasi interpolasi yang dipakai (Linear/Constant/Bezier campur?)
#   7. Keyframe skala yang berubah (Roblox membuangnya: joint hanya rotasi+translasi)
#
# Diasumsikan: scene fps 30, root bone = HumanoidRootPart
# atau Root/HumanoidRootNode (jalur avatar). Frame start 0 atau 1 keduanya boleh.
#
# Script ini HANYA melaporkan.

import bpy

ROOT_NAMES = {"HumanoidRootPart", "Root", "HumanoidRootNode"}
LOOP_TOLERANCE = 1e-3
# Semua channel satu bone dijumlahkan (lokasi + rotasi + skala), jadi angka ini
# lebih besar daripada "jumlah pose". Target per animasi ada di
# references/03-animation-craft.md.
KEYFRAME_BUDGET = 8

# Set False kalau animasi ini memang tidak loop (wave, emote, cutscene shot).
# Kalau True, frame awal dan akhir wajib identik — Roblox tidak menginterpolasi
# dari frame terakhir ke frame pertama.
LOOPED_ANIMATION = True

# channel yang menyimpan translasi
LOC_CHANNELS = ("location",)


def active_armature():
    obj = bpy.context.object
    if obj and obj.type == "ARMATURE":
        return obj
    for obj in bpy.data.objects:
        if obj.type == "ARMATURE":
            return obj
    return None


def active_action(armature):
    anim_data = getattr(armature, "animation_data", None)
    return anim_data.action if anim_data else None


def collect_fcurves(action):
    """Blender 4.4+ menyimpan f-curve di layer/strip/channelbag (slotted action).
    Di versi lama, action.fcurves langsung berisi semuanya. Fungsi ini menangani
    keduanya supaya script jalan di 3.x dan 4.x."""
    curves = list(getattr(action, "fcurves", []))

    if curves:
        return curves

    for layer in getattr(action, "layers", []):
        for strip in getattr(layer, "strips", []):
            for bag in getattr(strip, "channelbags", []):
                curves.extend(getattr(bag, "fcurves", []))
    return curves


def get_interpolation(fcurve):
    kps = fcurve.keyframe_points
    if not kps:
        return set()
    return {kp.interpolation for kp in kps}


def report(msg, indent=0):
    print("  " * indent + msg)


def audit_action(action):
    problems = 0

    fcurves = collect_fcurves(action)
    if not fcurves:
        print("[!!] action ini tidak punya f-curve yang terbaca.")
        print("     Kalau Blender 4.4+: pastikan action-nya memang terpasang di")
        print("     slot armature yang benar (Animation Data > Action Slot).")
        return 1

    frame_start = int(action.frame_range[0])
    frame_end = int(action.frame_range[1])
    duration = frame_end - frame_start

    print(f"  frame range action : {frame_start}..{frame_end} ({duration} frame)")
    scene = bpy.context.scene
    scene_start = int(scene.frame_start)
    scene_end = int(scene.frame_end)

    # Frame start boleh beda (0 atau 1) — yang penting scene tidak memotong action.
    # Beberapa exporter memakai scene range, bukan action range.
    if scene_start > frame_start or scene_end < frame_end:
        report(f"[!!] scene frame ({scene_start}..{scene_end}) memotong action "
               f"({frame_start}..{frame_end})")
        report("     (sebagian tool mengekspor sepanjang scene frame, bukan action)", 1)
        problems += 1
    elif scene_start != frame_start or scene_end != frame_end:
        report(f"[~] scene frame ({scene_start}..{scene_end}) lebih lebar dari action; aman")

    if int(scene.render.fps) != 30:
        report(f"[!!] scene fps {scene.render.fps}, seharusnya 30")
        report("     (durasi animasi akan beda antara Blender dan Roblox)", 1)
        problems += 1
    else:
        report("[ok] fps 30")

    per_bone_keys = {}
    root_loc_channels = []
    scale_channels = []
    interp_used = set()
    loop_deltas = []

    for fcurve in fcurves:
        data_path = fcurve.data_path
        bone_name = data_path.split('"')[1] if '"' in data_path else "(non-bone)"
        channel = data_path.split(".")[-1]

        per_bone_keys.setdefault(bone_name, 0)
        per_bone_keys[bone_name] += len(fcurve.keyframe_points)
        interp_used |= get_interpolation(fcurve)

        if bone_name in ROOT_NAMES and channel in LOC_CHANNELS:
            root_loc_channels.append(fcurve)

        if channel == "scale":
            scale_channels.append(fcurve)

        # loop seam
        # Dibandingkan pada frame awal dan frame akhir ACTION, bukan pada keyframe
        # pertama/terakhir f-curve ini: bone yang hanya di-key di tengah animasi
        # tetap perlu nilai yang sama di kedua ujung loop.
        #
        # Catatan: untuk rotasi quaternion, nilai yang sama kadang tersimpan dengan
        # tanda berlawanan (q dan -q adalah rotasi identik). Kalau delta hanya muncul
        # di rotation_quaternion dan animasinya terlihat mulus, itu kasus tersebut.
        try:
            first = fcurve.evaluate(frame_start)
            last = fcurve.evaluate(frame_end)
        except (TypeError, ValueError):
            continue
        delta = abs(last - first)
        if delta > LOOP_TOLERANCE:
            loop_deltas.append((data_path, channel, fcurve.array_index, delta))

    # root motion
    # Keyframe lokasi di root yang nilainya konstan (semuanya 0) tidak berbahaya,
    # dan banyak exporter memang menulisnya. Yang berbahaya adalah root yang
    # benar-benar bergerak.
    moving_root = []
    for fcurve in root_loc_channels:
        values = [kp.co[1] for kp in fcurve.keyframe_points]
        if not values:
            continue
        span = max(values) - min(values)
        if span > LOOP_TOLERANCE:
            # data_path berakhir dengan .location, index menunjukkan sumbu (0/1/2).
            axis = "XYZ"[fcurve.array_index] if fcurve.array_index < 3 else "?"
            moving_root.append((axis, min(values), max(values), span))

    if moving_root:
        report(f"[!!] root bone bergerak di {len(moving_root)} sumbu:")
        for axis, low, high, span in moving_root[:6]:
            report(f"- {axis}: {low:.4f} .. {high:.4f} (rentang {span:.4f})", 1)
        report("     (Roblox tidak memakai root motion; ini bikin kaki selip.)", 1)
        problems += 1
    elif root_loc_channels:
        report(f"[ok] root punya {len(root_loc_channels)} channel lokasi, semuanya statis")
    else:
        report("[ok] tidak ada keyframe translasi di root bone")

    # loop seam
    if not LOOPED_ANIMATION:
        report("[--] loop seam dilewati (LOOPED_ANIMATION = False)")
        if loop_deltas:
            report(f"     ({len(loop_deltas)} channel berbeda di awal vs akhir, wajar untuk non-loop)", 1)
    elif loop_deltas:
        report(f"[!!] {len(loop_deltas)} channel tidak sama di frame awal vs akhir:")
        for path, channel, index, delta in loop_deltas[:10]:
            axis = "XYZW"[index] if index < 4 else "?"
            report(f"- {channel}[{axis}] di {path} : delta {delta:.5f}", 1)
        report("     (Roblox tidak menginterpolasi akhir -> awal; ini bikin kedutan.)", 1)
        problems += 1
    else:
        report("[ok] loop seam bersih")

    # kepadatan keyframe
    over = {bone: count for bone, count in per_bone_keys.items() if count > KEYFRAME_BUDGET}
    if over:
        report(f"[~] {len(over)} bone melebihi {KEYFRAME_BUDGET} keyframe:")
        for bone, count in sorted(over.items(), key=lambda x: -x[1])[:5]:
            report(f"- {bone}: {count}", 1)
        report("     (bukan kesalahan, tapi biasanya tanda blocking belum benar.)", 1)

    total_keys = sum(per_bone_keys.values())
    report(f"[~] total {total_keys} keyframe di {len(per_bone_keys)} bone")

    # skala
    # Roblox hanya membawa rotasi dan translasi per joint (`Motor6D.Transform` itu
    # CFrame). Keyframe skala dibuang tanpa error, jadi squash/stretch lewat skala
    # bone tidak akan kelihatan di game.
    scaling = []
    for fcurve in scale_channels:
        values = [kp.co[1] for kp in fcurve.keyframe_points]
        if not values:
            continue
        if abs(max(values) - 1.0) > LOOP_TOLERANCE or abs(min(values) - 1.0) > LOOP_TOLERANCE:
            scaling.append((fcurve.data_path, fcurve.array_index))

    if scaling:
        report(f"[~] {len(scaling)} channel skala berubah; Roblox membuangnya:")
        for path, index in scaling[:5]:
            report(f"- {path}[{index}]", 1)
        report("     (squash/stretch lewat skala bone tidak sampai ke game.)", 1)

    # interpolasi
    if interp_used:
        report(f"[~] interpolasi yang dipakai: {sorted(interp_used)}")
        if len(interp_used) > 1:
            report("     (campur Linear + Bezier biasanya tidak disengaja.)", 1)

    return problems


def main():
    print("=== blender_audit_action ===")

    armature = active_armature()
    if not armature:
        print("[!!] tidak ada armature di scene ini.")
        return

    action = active_action(armature)
    if not action:
        print(f"[!!] armature '{armature.name}' tidak punya action aktif.")
        return

    print(f"armature : {armature.name}")
    print(f"action   : {action.name}")
    print(f"fps      : {bpy.context.scene.render.fps}")
    print()

    problems = audit_action(action)

    print()
    if problems == 0:
        print("=== lulus: tidak ada masalah yang memblokir ekspor ===")
    else:
        print(f"=== {problems} masalah memblokir ekspor; perbaiki dulu ===")


main()
