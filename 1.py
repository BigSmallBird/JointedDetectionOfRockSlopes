import os, re

dir_path = r"F:\workSpace\test2\code\JointSurvey\labels_my-project-name_2025-10-31-12-17-24"
img_path = r"F:\workSpace\test2\code\JointSurvey\train1000"
start, end = 6247, 7246

label_ids = set()
for name in os.listdir(dir_path):
    m = re.fullmatch(r'(\d+)\.txt', name)
    if m:
        label_ids.add(int(m.group(1)))

for i in range(start, end + 1):
    if i not in label_ids:
        img_file = os.path.join(img_path, f"{i}.png")
        if os.path.exists(img_file):
            os.remove(img_file)