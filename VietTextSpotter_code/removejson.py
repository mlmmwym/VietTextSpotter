import json  
import random  
import argparse  
import os  

def remove_samples(json_file, output_file, num_to_remove, random_removal=False):  
    """  
    从COCO格式的JSON文件中删除指定数量的图像样本及其相关标注  
    
    参数:  
        json_file (str): 输入JSON文件路径  
        output_file (str): 输出JSON文件路径  
        num_to_remove (int): 要删除的图像样本数量  
        random_removal (bool): 是否随机删除样本  
    """  
    # 读取JSON文件  
    with open(json_file, 'r', encoding='utf-8') as f:  
        data = json.load(f)  
    
    # 检查是否为COCO格式  
    if not isinstance(data, dict) or 'images' not in data:  
        print(f"警告: 文件可能不是COCO格式。文件结构: {type(data)}")  
        if isinstance(data, list):  
            print(f"文件包含一个列表，长度为 {len(data)}")  
        elif isinstance(data, dict):  
            print(f"文件包含一个字典，键为: {list(data.keys())}")  
        else:  
            print(f"未知文件结构: {type(data)}")  
        return  

    # 计算原始图像数量  
    total_images = len(data['images'])  
    print(f"原始文件包含 {total_images} 张图像")  
    
    # 检查要删除的样本数量是否合理  
    if num_to_remove >= total_images:  
        raise ValueError(f"要删除的图像数量({num_to_remove})大于或等于总图像数({total_images})")  
    
    # 选择要保留的图像  
    if random_removal:  
        # 随机选择要保留的图像  
        images_to_keep = random.sample(data['images'], total_images - num_to_remove)  
    else:  
        # 按顺序删除前面的图像  
        images_to_keep = data['images'][num_to_remove:]  
    
    # 提取要保留的图像ID  
    keep_image_ids = {img['id'] for img in images_to_keep}  
    
    # 筛选相关的标注  
    if 'annotations' in data:  
        annotations_to_keep = [ann for ann in data['annotations'] if ann['image_id'] in keep_image_ids]  
        original_annotations = len(data['annotations'])  
        print(f"原始标注数量: {original_annotations}")  
        print(f"保留标注数量: {len(annotations_to_keep)}")  
        data['annotations'] = annotations_to_keep  
    
    # 更新图像列表  
    data['images'] = images_to_keep  
    
    # 保存到新文件  
    with open(output_file, 'w', encoding='utf-8') as f:  
        json.dump(data, f, indent=2, ensure_ascii=False)  
    
    print(f"已删除 {num_to_remove} 张图像")  
    print(f"新文件包含 {len(images_to_keep)} 张图像")  
    print(f"已保存到: {output_file}")  

if __name__ == "__main__":  
    parser = argparse.ArgumentParser(description="从COCO格式的JSON文件中删除指定数量的图像及其标注")  
    parser.add_argument("--input", type=str, default="/root/data1/JLY/ESTextSpotter-main/datasets/vintext/test.json", help="输入JSON文件路径")  
    parser.add_argument("--output", type=str, default="/root/data1/JLY/ESTextSpotter-main/datasets/vintext/test2.json", help="输出JSON文件路径")  
    parser.add_argument("--remove", type=int, default=497, help="要删除的图像数量")  
    parser.add_argument("--random", default=497, help="是否随机删除样本")  
    
    args = parser.parse_args()  
    
    # 使用命令行参数，如果没有提供，则使用默认值  
    remove_samples(args.input, args.output, args.remove, args.random)  