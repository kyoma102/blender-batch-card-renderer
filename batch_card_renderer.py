import bpy
import os

# ================================================================
#                       用户可修改的参数
# ================================================================

# 1. 输出文件的完整路径
# Windows: "C:/Desktop/output" （示例）
# macOS: "/Users/ryanchan/Desktop/Blender 开发/batch-card-renderer/output"（示例）
output_folder = "/Users/ryanchan/Desktop/Blender 开发/batch-card-renderer/output" # <--- 根据实际保存的文件夹修改这里的路径

# 2. 编号范围
start_number = 50 #  <--- 这里代表生成的起始编号
end_number = 52  # <--- 这里代表生成的最终编号

# 3. 四个实体文字对象的名称
template_object_names = [
    "0",       
    "0.001",   
    "3.002",   
    "3.003"
]

# ================================================================
#                           脚本逻辑
# ================================================================

def hide_all_other_digits(templates):
    print("--- 正在隱藏所有非必要的數字對象 ---")
    all_known_names = [
        ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"],
        ["0.001", "1.001", "2.001", "3.001", "4.001", "5.001", "6.001", "7.001", "8.001", "9.001"],
        ["0.002", "1.002", "2.002", "3.002", "4.002", "5.002", "6.002", "7.002", "8.002", "9.002"],
        ["0.003", "1.003", "2.003", "3.003", "4.003", "5.003", "6.003", "7.003", "8.003", "9.003"]
    ]
    all_flat = [name for group in all_known_names for name in group]
    for name in all_flat:
        if name not in templates and name in bpy.data.objects:
            bpy.data.objects[name].hide_render = True
            bpy.data.objects[name].hide_viewport = True


def main_render_process():
    for name in template_object_names:
        if name not in bpy.data.objects:
            print(f"錯誤：在場景中找不到模板對象 '{name}'！請檢查 'template_object_names' 列表。")
            return
        
        template_obj = bpy.data.objects[name]
        template_obj.hide_render = False
        template_obj.hide_viewport = False
        if template_obj.type != 'FONT':
            print(f"錯誤：對象 '{name}' 不是一個文字對象！")
            return

    hide_all_other_digits(template_object_names)

    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    scene = bpy.context.scene
    original_filepath = scene.render.filepath
    
    print(f"腳本開始執行（內容修改模式），準備渲染 {start_number} 到 {end_number}。")

    for i in range(start_number, end_number + 1):
        number_str = f"{i:04d}"
        print(f"正在處理編號: {number_str}")
        
        for position, digit_char in enumerate(number_str):
            template_name = template_object_names[position]
            text_object = bpy.data.objects[template_name]
            text_object.data.body = digit_char 
        
        bpy.context.view_layer.update()

        filename = f"member_{number_str}{scene.render.file_extension}"
        scene.render.filepath = os.path.join(output_folder, filename)
        bpy.ops.render.render(write_still=True)

    scene.render.filepath = original_filepath
    print("\n" + "="*30)
    print("所有渲染任務已完成！")
    print(f"圖片已保存至: {output_folder}")
    print("="*30)

main_render_process()