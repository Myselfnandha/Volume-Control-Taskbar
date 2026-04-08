from PIL import Image
import os

def convert_to_ico(png_path, ico_path):
    img = Image.open(png_path)
    # The standard icon sizes for Windows
    icon_sizes = [(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
    img.save(ico_path, sizes=icon_sizes)
    print(f"Converted {png_path} to {ico_path}")

if __name__ == "__main__":
    assets_dir = "assets"
    convert_to_ico(os.path.join(assets_dir, "icon_active.png"), os.path.join(assets_dir, "icon_active.ico"))
    convert_to_ico(os.path.join(assets_dir, "icon_muted.png"), os.path.join(assets_dir, "icon_muted.ico"))
