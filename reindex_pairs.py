import os
import re

IMG_DIR = r"F:\workSpace\test2\code\JointSurvey\train1000"
LBL_DIR = r"F:\workSpace\test2\code\JointSurvey\labels_my-project-name_2025-10-31-12-17-24"


def list_numeric_basenames(directory: str, pattern: str):
    numeric_ids = set()
    try:
        for name in os.listdir(directory):
            if re.fullmatch(pattern, name):
                numeric_ids.add(int(name.split('.')[0]))
    except FileNotFoundError:
        raise SystemExit(f"目录不存在: {directory}")
    return numeric_ids


def main():
    # 仅重命名成对存在的 (id.png, id.txt)，保证图像与标签的一一对应
    img_ids = list_numeric_basenames(IMG_DIR, r"\d+\.png")
    lbl_ids = list_numeric_basenames(LBL_DIR, r"\d+\.txt")

    common_ids = sorted(img_ids & lbl_ids)
    if not common_ids:
        print("未找到图像与标签的共同编号，未进行任何修改。")
        return

    tmp_suffix = ".__tmp_move__"

    # 第一步：全部改为临时名，避免目标名冲突
    moved_imgs = 0
    moved_lbls = 0
    for fid in common_ids:
        src_img = os.path.join(IMG_DIR, f"{fid}.png")
        tmp_img = os.path.join(IMG_DIR, f"{fid}.png{tmp_suffix}")
        if os.path.exists(src_img):
            os.replace(src_img, tmp_img)
            moved_imgs += 1

        src_lbl = os.path.join(LBL_DIR, f"{fid}.txt")
        tmp_lbl = os.path.join(LBL_DIR, f"{fid}.txt{tmp_suffix}")
        if os.path.exists(src_lbl):
            os.replace(src_lbl, tmp_lbl)
            moved_lbls += 1

    # 第二步：按顺序 1..N 赋予最终文件名
    renamed_pairs = 0
    for idx, fid in enumerate(common_ids, start=1):
        tmp_img = os.path.join(IMG_DIR, f"{fid}.png{tmp_suffix}")
        dst_img = os.path.join(IMG_DIR, f"{idx}.png")
        if os.path.exists(tmp_img):
            os.replace(tmp_img, dst_img)

        tmp_lbl = os.path.join(LBL_DIR, f"{fid}.txt{tmp_suffix}")
        dst_lbl = os.path.join(LBL_DIR, f"{idx}.txt")
        if os.path.exists(tmp_lbl):
            os.replace(tmp_lbl, dst_lbl)

        renamed_pairs += 1

    print(
        f"已按共同编号重命名 {renamed_pairs} 对文件为 1..{renamed_pairs}。\n"
        f"图像目录: {IMG_DIR}\n"
        f"标签目录: {LBL_DIR}\n"
        f"说明: 仅重命名同时存在的 id.png 与 id.txt；不成对的文件保持原名。"
    )


if __name__ == "__main__":
    main()


