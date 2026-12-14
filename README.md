# opencv-practice

我的第一个 OpenCV 图像处理练手项目，熟悉图片读取、灰度化、滤波、画框和结果保存。

## 环境

- Python 3.13
- opencv-python 5.1
- numpy 2.5

## 安装依赖

```bash
python -m pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

## 运行

```bash
python image_tool.py
```

## 功能说明

脚本会先生成一张带红色矩形、绿色圆形的测试图，然后依次：

1. 灰度化 → `output/gray.jpg`
2. 高斯滤波（平滑去噪）→ `output/blurred.jpg`
3. 在原图上画矩形框 → `output/marked.jpg`

运行后会弹出窗口显示标注图，按任意键关闭。

## 目录说明

- `image_tool.py`：图像处理主脚本
- `output/`：处理结果输出目录（生成的图片不纳入 Git）
