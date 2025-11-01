import cv2
from ultralytics import YOLO
import numpy as np 
import os


class TranditionnalDefectDetection:
    """传统图像处理的缺陷检测工具类。
    主要提供：灰度/模糊/二值化、边缘检测、形态学差分、轮廓查找、模板匹配等常用操作。
    """
    def __init__(self):
        self.frame = None
        self.binary_frame = None
        self.gray_frame = None
        self.blur_frame = None

    def set_frame(self, frame):
        self.frame = frame
        # 清除上次处理缓存
        self.gray_frame = None
        self.blur_frame = None
        self.binary_frame = None


    # ----------------- 基本预处理 -----------------
    def ensure_gray(self, frame):
        src = frame if frame is not None else self.frame
        if src is None:
            raise ValueError("No frame available for gray conversion")
        if src.ndim == 3 and src.shape[2] == 3:
            self.gray_frame = cv2.cvtColor(src, cv2.COLOR_BGR2GRAY)
        else:
            self.gray_frame = src.copy()
        return self.gray_frame



    def ensure_blur(self, frame: np.ndarray | None = None, ksize: tuple[int, int] = (5, 5)) -> np.ndarray:
        """确保并返回高斯模糊图（基于灰度图）。"""
        gray = self.ensure_gray(frame)
        self.blur_frame = cv2.GaussianBlur(gray, ksize, 0)
        return self.blur_frame



    def binarize(self, frame: np.ndarray | None = None, thresh: int = 127,
                 maxval: int = 255, method: int = cv2.THRESH_BINARY) -> np.ndarray:
        """对 (blur) 图像进行阈值二值化并返回二值图。"""
        blur = self.ensure_blur(frame)
        _, self.binary_frame = cv2.threshold(blur, thresh, maxval, method)
        return self.binary_frame



    def transform(self, frame: np.ndarray) -> np.ndarray:
        """将单通道图像转换为 3 通道（用于可视化或模型输入）。"""
        if frame is None:
            raise ValueError("transform requires a frame input")
        if frame.ndim == 3 and frame.shape[2] == 3:
            return frame
        return cv2.cvtColor(frame, cv2.COLOR_GRAY2BGR)



    def colorful_threshold(self, frame: np.ndarray | None = None,
                           lower: tuple[int, int, int] = (0, 0, 0),
                           upper: tuple[int, int, int] = (255, 255, 255)) -> np.ndarray:
        """基于颜色范围的阈值（inRange），返回掩码（二值图）。"""
        src = frame if frame is not None else self.frame
        if src is None:
            raise ValueError("No frame available for colorful threshold")
        mask = cv2.inRange(src, np.array(lower, dtype=np.uint8), np.array(upper, dtype=np.uint8))
        self.binary_frame = mask
        return mask



    def edge_detection(self, frame: np.ndarray | None = None, low: int = 100, high: int = 200) -> np.ndarray:
        """对灰度图进行 Canny 边缘检测。"""
        gray = self.ensure_gray(frame)
        edges = cv2.Canny(gray, low, high)
        return edges


    def morphological_contraction_difference(self, frame: np.ndarray | None = None,
                                             kernel_size: tuple[int, int] = (5, 5)) -> np.ndarray:
        bin_img = self.binarize(frame)
        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, kernel_size)
        eroded = cv2.erode(bin_img, kernel, iterations=1)
        dilated = cv2.dilate(bin_img, kernel, iterations=1)
        difference = cv2.absdiff(dilated, eroded)
        return difference

    # ----------------- 轮廓 -----------------
    def find_contours(self, binary: np.ndarray | None = None, min_area: int = 50):
        """查找并返回过滤后的轮廓列表 (contours, hierarchy)。"""
        bin_img = binary if binary is not None else self.binary_frame
        if bin_img is None:
            raise ValueError("No binary image available for contour detection")
        contours, hierarchy = cv2.findContours(bin_img.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        filtered = [c for c in contours if cv2.contourArea(c) >= min_area]
        return filtered, hierarchy



    def draw_contours(self, image: np.ndarray | None = None, contours=None,
                      color: tuple[int, int, int] = (0, 255, 0), thickness: int = 2) -> np.ndarray:
        if image is None:
            # 尝试使用原始帧
            if self.frame is None:
                raise ValueError("No image available to draw contours")
            image = self.frame.copy()
        else:
            image = image.copy()
        if contours is None:
            contours, _ = self.find_contours()
        cv2.drawContours(image, contours, -1, color, thickness)
        return image


    def template_match(self, image: np.ndarray, template: np.ndarray, method=cv2.TM_CCOEFF_NORMED,
                       threshold: float = 0.8):
        """在 image 中查找 template，返回匹配的矩形列表 (x, y, w, h, score)。"""
        if image is None or template is None:
            return []
        res = cv2.matchTemplate(image, template, method)
        loc = np.where(res >= threshold)
        matches = []
        th, tw = template.shape[:2]
        for pt in zip(*loc[::-1]):
            score = float(res[pt[1], pt[0]])
            matches.append((int(pt[0]), int(pt[1]), int(tw), int(th), score))
        return matches


    def get_frame(self) -> np.ndarray | None:
        return self.frame

    def get_gray_frame(self) -> np.ndarray | None:
        return self.gray_frame

    def get_blur_frame(self) -> np.ndarray | None:
        return self.blur_frame


class Model:
    def __init__(self, img):
        # 优先使用给定绝对路径的权重；不存在则尝试相对路径或公共权重
        default_weight_path = r"F:\workSpace\test2\code\JointSurvey\defect-yolo11x-10243\weights\best.pt"
        weight_path = default_weight_path
        if not os.path.exists(default_weight_path):
            rel_candidate = os.path.join(os.path.dirname(__file__), "weights", "best.pt")
            weight_path = rel_candidate if os.path.exists(rel_candidate) else "yolo11x.pt"
        self.model = YOLO(weight_path)
        self.img = img
        self.confidences = []
        self.boxes_xyxy = []
        self.class_ids = []
        self.masks = None
        self.keypoints = None
        self.detect = TranditionnalDefectDetection()


    def get_the_handleImg(self, img):
        if img is None:
            print("The img is NONE!!!")
            exit()
        inference_img = img
        if inference_img.ndim == 2 or (inference_img.ndim == 3 and inference_img.shape[2] == 1):
            inference_img = cv2.cvtColor(inference_img, cv2.COLOR_GRAY2BGR)
        
        results = self.model(inference_img)[0]
        handel_img = img.copy()

        # 重置收集容器
        self.boxes_xyxy = []
        self.confidences = []
        self.class_ids = []

        if results.boxes is None or len(results.boxes) == 0:
            return handel_img

        h_img, w_img = inference_img.shape[:2]

        for box, conf, cls in zip(results.boxes.xyxy, results.boxes.conf, results.boxes.cls):
            if box is None:
                continue
            x1, y1, x2, y2 = [int(round(v)) for v in box.tolist()]

            # 边界裁剪
            x1 = max(0, min(w_img - 1, x1))
            y1 = max(0, min(h_img - 1, y1))
            x2 = max(0, min(w_img, x2))
            y2 = max(0, min(h_img, y2))
            if x2 <= x1 or y2 <= y1:
                continue

            self.boxes_xyxy.append((x1, y1, x2, y2))
            self.confidences.append(float(conf))
            self.class_ids.append(int(cls))

            cropped = inference_img[y1:y2, x1:x2]
            try:
                self.detect.set_frame(cropped.copy())
                diff = self.detect.morphological_contraction_difference()
            except Exception:
                diff = None

            if diff is not None:
                try:
                    contours, _ = self.detect.find_contours(diff, min_area=50)
                    shifted_contours = []
                    for cnt in contours:
                        cnt2 = cnt.copy()
                        cnt2[:, 0, 0] = cnt2[:, 0, 0] + x1
                        cnt2[:, 0, 1] = cnt2[:, 0, 1] + y1
                        shifted_contours.append(cnt2)
                    # 绘制检测框与信息
                    cv2.rectangle(handel_img, (x1, y1), (x2, y2), (0, 255, 255), 2)
                    cv2.putText(
                        handel_img,
                        f"cls:{int(cls)} conf:{float(conf):.2f}",
                        (x1, max(0, y1 - 5)),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.7,
                        (255, 255, 0),
                        2,
                        cv2.LINE_AA,
                    )
                    handel_img = cv2.drawContours(handel_img, shifted_contours, -1, (0, 0, 255), 2)
                except Exception:
                    # 即使传统处理失败，也不影响基本可视化
                    cv2.rectangle(handel_img, (x1, y1), (x2, y2), (0, 255, 255), 2)
                    cv2.putText(
                        handel_img,
                        f"cls:{int(cls)} conf:{float(conf):.2f}",
                        (x1, max(0, y1 - 5)),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.7,
                        (255, 255, 0),
                        2,
                        cv2.LINE_AA,
                    )

        return handel_img