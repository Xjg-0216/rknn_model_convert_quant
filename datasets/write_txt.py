import os

def write_image_paths_to_txt(folder_path, output_file="sky_img_paths.txt", recursive=True):
    """
    将文件夹中的图像文件路径写入到文本文件中
    """
    # 支持的图像文件扩展名
    image_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp']
    
    with open(output_file, 'w', encoding='utf-8') as f:
        if recursive:
            # 递归遍历所有子文件夹
            for root, _, files in os.walk(folder_path):
                for file in files:
                    if os.path.splitext(file)[1].lower() in image_extensions:
                        file_path = os.path.join(root, file)
                        f.write(file_path + '\n')
        else:
            # 仅遍历当前文件夹
            for file in os.listdir(folder_path):
                if os.path.splitext(file)[1].lower() in image_extensions:
                    file_path = os.path.join(folder_path, file)
                    f.write(file_path + '\n')
    
    print(f"已完成！图像路径已保存到 {output_file}")


if __name__ == "__main__":
    target_folder = "/workspace/datasets/sky_data"
    if os.path.isdir(target_folder):
        write_image_paths_to_txt(target_folder)
    else:
        print("error")