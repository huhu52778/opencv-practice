# image_tool.py —— OpenCV 入门图像处理小工具
import os

import cv2
import numpy as np

# 结果输出目录，不存在就自动创建
OUT_DIR = "output"
os.makedirs(OUT_DIR, exist_ok=True)


def make_sample_image(width=640, height=480):
    """生成一张带矩形和圆形的测试图，避免依赖外部图片。"""
    # 浅灰色背景，形状为 高 x 宽 x 通道，BGR 三通道
    img = np.full((height, width, 3), 220, dtype=np.uint8)
    # 画红色实心矩形（OpenCV 颜色顺序是 BGR）
    cv2.rectangle(img, (80, 80), (260, 240), (0, 0, 255), -1)
    # 画绿色实心圆形
    cv2.circle(img, (430, 240), 90, (0, 200, 0), -1)
    return img


def main():
    # 1. 生成测试图
    img = make_sample_image()

    # 2. 灰度化：彩色图转单通道灰度图
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # 3. 高斯滤波：对图像做平滑、抑制噪声
    blurred = cv2.GaussianBlur(img, (5, 5), 0)

    # 4. 复制一份原图，在上面画蓝色矩形框（线宽 3）
    marked = img.copy()
    cv2.rectangle(marked, (80, 80), (260, 240), (255, 0, 0), 3)

    # 5.进行边缘检测
    edges = cv2.Canny(gray,50,150)

    # 5. 把结果保存到 output 目录
    cv2.imwrite(os.path.join(OUT_DIR, "gray.jpg"), gray)
    cv2.imwrite(os.path.join(OUT_DIR, "blurred.jpg"), blurred)
    cv2.imwrite(os.path.join(OUT_DIR, "marked.jpg"), marked)
    cv2.imwrite(os.path.join(OUT_DIR, "edges.jpg"), edges)
    print("处理完成，结果保存在 output/ 目录")

    # 6. 弹窗显示标注图，按任意键关闭窗口
    cv2.imshow("marked", marked)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
