import sys
import os
from PIL import Image

def create_ico(input_path):
    # 1. 检查文件是否存在
    if not os.path.exists(input_path):
        print(f"错误: 找不到文件 '{input_path}'")
        return

    try:
        # 2. 打开图片
        img = Image.open(input_path)
        
        # 3. 定义输出文件名 (同名，但在当前目录下改为 .ico 后缀)
        file_name = os.path.splitext(os.path.basename(input_path))[0]
        output_path = f"{file_name}.ico"

        # 4. 定义 Windows 图标的标准尺寸列表
        # 这一步是 FFmpeg 很难做到的，它保证了图标在不同缩放比例下都清晰
        icon_sizes = [(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)]

        # 5. 保存 (使用 Lanczos 滤镜进行高质量重采样)
        print(f"正在转换: {input_path} -> {output_path} ...")
        img.save(output_path, format='ICO', sizes=icon_sizes)
        
        print(f"✅ 成功! 图标已保存为: {output_path}")

    except Exception as e:
        print(f"❌ 转换失败: {e}")

if __name__ == "__main__":
    # 简单的命令行参数处理
    if len(sys.argv) < 2:
        print("用法: python img2ico.py <图片路径>")
        print("示例: python img2ico.py my_icon.png")
    else:
        # 支持拖拽文件或命令行传参
        input_file = sys.argv[1]
        create_ico(input_file)