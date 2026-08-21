# watermark-remove

🎨 快速简单的 AI 水印去除工具 - 轻松移除图片左上角的"AI生成"标签

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## ✨ 功能特点

✅ **多种去水印算法**
- **Inpainting** (默认) - 内容感知填充，质量最好
- **Blur** - 快速模糊处理
- **Clone** - 从周围区域克隆
- **Average** - 使用平均颜色填充

✅ **批量处理** - 一次处理整个文件夹
✅ **多格式支持** - JPG、PNG、BMP 等
✅ **递归处理** - 自动处理嵌套文件夹
✅ **处理日志** - 生成详细的 JSON 处理日志
✅ **高度可定制** - 调整水印区域大小和位置

## 🚀 快速开始

### 前置要求
- Python 3.8+
- pip

### 1️⃣ 安装

```bash
# 克隆仓库
git clone https://github.com/hzcn/watermark_remove.git
cd watermark_remove

# 创建虚拟环境（推荐）
python -m venv venv

# 激活虚拟环境
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### 2️⃣ 最简单的用法

**处理单张图片**
```bash
python -m src.watermark_remover.cli -i input.jpg -o output.jpg
```

**批量处理文件夹**
```bash
python -m src.watermark_remover.cli -i ./images/ -o ./output/ --batch
```

## 📚 详细使用说明

### 单张图片处理

```bash
# 基础用法
python -m src.watermark_remover.cli -i image.jpg -o output.jpg

# 使用不同的去水印方法
python -m src.watermark_remover.cli -i image.jpg -o output.jpg -m blur
```

### 批量处理目录

```bash
# 简单批量处理
python -m src.watermark_remover.cli -i ./images/ -o ./output/ --batch

# 递归处理子文件夹
python -m src.watermark_remover.cli -i ./images/ -o ./output/ --batch --recursive

# 自定义水印区域大小
python -m src.watermark_remover.cli -i ./images/ -o ./output/ --batch --width 250 --height 100

# 保存处理日志
python -m src.watermark_remover.cli -i ./images/ -o ./output/ --batch --log
```

### 完整示例

```bash
python -m src.watermark_remover.cli \
  -i ./my_images/ \
  -o ./output/ \
  -m inpainting \
  --width 200 \
  --height 80 \
  --batch \
  --recursive \
  --log
```

## 🔧 参数说明

| 参数 | 说明 | 默认值 |
|------|------|-------|
| `-i, --input` | 输入图片或文件夹路径 | 必填 |
| `-o, --output` | 输出图片或文件夹路径 | 必填 |
| `-m, --method` | 去水印方法 (inpainting/blur/clone/average) | inpainting |
| `--width` | 水印区域宽度（像素） | 200 |
| `--height` | 水印区域高度（像素） | 80 |
| `--batch` | 批量处理模式 | 否 |
| `--recursive` | 递归处理子文件夹 | 否 |
| `--extensions` | 处理的文件扩展名（逗号分隔） | jpg,jpeg,png,bmp |
| `--log` | 保存处理日志 | 否 |

## 🐍 Python API 使用

你也可以在 Python 代码中直接调用：

### 单张图片

```python
from src.watermark_remover import WatermarkRemover
import cv2

# 加载图片
image = cv2.imread('image.jpg')

# 创建去水印工具
remover = WatermarkRemover(method='inpainting')

# 移除水印（默认左上角，200x80 区域）
result = remover.remove_watermark_from_corner(
    image,
    region_width=200,
    region_height=80
)

# 保存结果
cv2.imwrite('output.jpg', result)
```

### 批量处理

```python
from src.watermark_remover import BatchProcessor

# 创建批处理器
processor = BatchProcessor(
    method='inpainting',
    region_width=200,
    region_height=80
)

# 处理文件夹
summary = processor.process_directory(
    input_dir='./images/',
    output_dir='./output/',
    extensions=['.jpg', '.png'],
    recursive=True,
    save_log=True
)

# 查看结果
print(f"成功处理: {summary['processed']} 张")
print(f"处理失败: {summary['failed']} 张")
print(f"成功率: {summary['success_rate']*100:.1f}%")
```

## 📊 去水印方法对比

| 方法 | 速度 | 质量 | 最适用 |
|------|------|------|--------|
| **Inpainting** | 中等 | ⭐⭐⭐⭐⭐ | 通常首选 |
| **Blur** | 快速 | ⭐⭐ | 快速预览 |
| **Clone** | 快速 | ⭐⭐⭐ | 背景均匀 |
| **Average** | 最快 | ⭐⭐ | 小水印 |

## 💡 使用技巧

1. **调整水印区域大小**
   - 如果检测不准确，尝试增加 `--width` 和 `--height`
   - 例如：`--width 250 --height 100`

2. **选择合适的去水印方法**
   - 复杂背景：使用 `inpainting` (默认)
   - 简单背景：使用 `average` (最快)
   - 统一背景：使用 `clone` (效果好)

3. **大批量处理**
   - 使用 `--recursive` 处理嵌套文件夹
   - 可保存 `--log` 查看详细结果

4. **先测试再批处理**
   ```bash
   # 先测试单张图片
   python -m src.watermark_remover.cli -i test.jpg -o test_output.jpg
   # 满意后再批量处理
   python -m src.watermark_remover.cli -i ./images/ -o ./output/ --batch
   ```

## 🆘 常见问题

### Q: 去水印效果不好怎么办？
A: 尝试以下方法：
- 增加 `--width` 和 `--height` 值覆盖整个水印
- 切换到 `inpainting` 方法（如果还没用）
- 确保水印确实在左上角

### Q: 处理大量图片时内存不足？
A: 
- 分次处理，减小每次处理的数量
- 降低图片分辨率再处理

### Q: 某些图片无法识别？
A:
- 检查文件扩展名是否支持 (.jpg, .png, .bmp)
- 尝试其他图片格式
- 确保图片文件未损坏

## 📝 输出说明

### 处理日志示例（processing_log.json）

```json
{
  "summary": {
    "total": 100,
    "processed": 98,
    "failed": 2,
    "success_rate": 0.98
  },
  "results": [
    {
      "input": "/path/to/image1.jpg",
      "output": "/path/to/output/image1_removed.jpg",
      "status": "success"
    },
    {
      "input": "/path/to/image2.jpg",
      "error": "Could not read image",
      "status": "failed"
    }
  ]
}
```

## 📄 许可证

MIT License - 任何目的都可使用

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 👤 作者

hzcn

---

**祝你使用愉快！🎉**
