import os
import random
import shutil

def get_all_image_paths(folder_path, recursive=True):
    image_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp']
    image_paths = []

    if recursive:
        for root, _, files in os.walk(folder_path):
            for file in files:
                if os.path.splitext(file)[1].lower() in image_extensions:
                    image_paths.append(os.path.join(root, file))
    else:
        for file in os.listdir(folder_path):
            if os.path.splitext(file)[1].lower() in image_extensions:
                image_paths.append(os.path.join(folder_path, file))

    return image_paths


def sample_and_copy_images(image_paths, sample_count, output_folder):
    os.makedirs(output_folder, exist_ok=True)
    sampled = random.sample(image_paths, min(sample_count, len(image_paths)))
    copied_paths = []

    for idx, path in enumerate(sampled):
        filename = f"{idx:04d}_" + os.path.basename(path)
        dest_path = os.path.join(output_folder, filename)
        shutil.copy(path, dest_path)
        copied_paths.append(dest_path)

    return copied_paths


def write_paths_to_txt(paths, output_txt):
    with open(output_txt, 'w', encoding='utf-8') as f:
        for path in paths:
            f.write(path + '\n')
    print(f"路径已保存到: {output_txt}")


if __name__ == "__main__":
    target_folder = "/home/xujg/code/rknn_model_zoo-v2.3.2/datasets/add_kjg_quant_dataset_230"
    output_sample_folder = "/home/xujg/code/rknn_model_zoo-v2.3.2/datasets/sampled_200"
    output_txt = "sampled_200.txt"
    sample_count = 200

    if not os.path.isdir(target_folder):
        print("目标文件夹不存在")
    else:
        all_images = get_all_image_paths(target_folder)

        if len(all_images) == 0:
            print("未找到任何图像")
        else:
            print(f"{len(all_images)} 张图像，开始采样 {sample_count} 张...")
            sampled_paths = sample_and_copy_images(all_images, sample_count, output_sample_folder)

            write_paths_to_txt(sampled_paths, output_txt)

            print("✅ 完成！")
