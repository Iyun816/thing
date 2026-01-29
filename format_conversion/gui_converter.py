#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
图片格式转换工具 - GUI版本
提供图形界面，方便用户操作
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
import threading
from datetime import datetime
from PIL import Image
import queue

class ImageConverterGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Re椿夏")
        self.root.geometry("600x500")
        self.root.resizable(True, True)
        
        # 支持的格式
        self.supported_formats = {
            'JPG': 'jpg',
            'PNG': 'png', 
            'WEBP': 'webp',
            'BMP': 'bmp',
            'TIFF': 'tiff',
            'GIF': 'gif',
            'ICO': 'ico'
        }
        
        # 变量
        self.input_folder = tk.StringVar(value="img")
        self.output_format = tk.StringVar(value="png")
        self.quality = tk.IntVar(value=95)
        self.progress_var = tk.DoubleVar()
        self.status_var = tk.StringVar(value="就绪")
        
        # 创建界面
        self.create_widgets()
        
        # 消息队列用于线程通信
        self.message_queue = queue.Queue()
        self.check_queue()
        
    def create_widgets(self):
        """创建界面组件"""
        # 主框架
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 配置网格权重
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # 标题
        title_label = ttk.Label(main_frame, text="图片格式转换工具", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # 输入文件夹选择
        ttk.Label(main_frame, text="输入文件夹:").grid(row=1, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.input_folder, width=40).grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(5, 5))
        ttk.Button(main_frame, text="浏览", command=self.browse_input_folder).grid(row=1, column=2, padx=(5, 0))
        
        # 输出格式选择
        ttk.Label(main_frame, text="输出格式:").grid(row=2, column=0, sticky=tk.W, pady=5)
        format_frame = ttk.Frame(main_frame)
        format_frame.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5)
        
        for i, (display_name, value) in enumerate(self.supported_formats.items()):
            ttk.Radiobutton(format_frame, text=display_name, variable=self.output_format, 
                           value=value).grid(row=i//4, column=i%4, sticky=tk.W, padx=(0, 10))
        
        # 质量设置
        ttk.Label(main_frame, text="图片质量:").grid(row=3, column=0, sticky=tk.W, pady=5)
        quality_frame = ttk.Frame(main_frame)
        quality_frame.grid(row=3, column=1, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Scale(quality_frame, from_=1, to=100, variable=self.quality, 
                 orient=tk.HORIZONTAL, length=200).grid(row=0, column=0, sticky=(tk.W, tk.E))
        ttk.Label(quality_frame, textvariable=self.quality).grid(row=0, column=1, padx=(10, 0))
        quality_frame.columnconfigure(0, weight=1)
        
        # 文件列表
        ttk.Label(main_frame, text="图片文件:").grid(row=4, column=0, sticky=(tk.W, tk.N), pady=(10, 5))
        
        # 创建文件列表框架
        list_frame = ttk.Frame(main_frame)
        list_frame.grid(row=4, column=1, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(10, 5))
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)
        
        # 文件列表
        self.file_listbox = tk.Listbox(list_frame, height=8)
        self.file_listbox.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 滚动条
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.file_listbox.yview)
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.file_listbox.configure(yscrollcommand=scrollbar.set)
        
        # 按钮框架
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=5, column=0, columnspan=3, pady=(20, 10))
        
        ttk.Button(button_frame, text="刷新文件列表", command=self.refresh_file_list).grid(row=0, column=0, padx=(0, 10))
        ttk.Button(button_frame, text="开始转换", command=self.start_conversion).grid(row=0, column=1, padx=(0, 10))
        ttk.Button(button_frame, text="打开输出文件夹", command=self.open_output_folder).grid(row=0, column=2)
        
        # 进度条
        ttk.Label(main_frame, text="转换进度:").grid(row=6, column=0, sticky=tk.W, pady=(10, 5))
        self.progress_bar = ttk.Progressbar(main_frame, variable=self.progress_var, maximum=100)
        self.progress_bar.grid(row=6, column=1, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 5))
        
        # 状态栏
        status_frame = ttk.Frame(main_frame)
        status_frame.grid(row=7, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
        status_frame.columnconfigure(0, weight=1)
        
        ttk.Label(status_frame, text="状态:").grid(row=0, column=0, sticky=tk.W)
        self.status_label = ttk.Label(status_frame, textvariable=self.status_var)
        self.status_label.grid(row=0, column=1, sticky=tk.W, padx=(5, 0))
        
        # 配置行列权重
        main_frame.rowconfigure(4, weight=1)
        
        # 初始化文件列表
        self.refresh_file_list()
    
    def browse_input_folder(self):
        """浏览输入文件夹"""
        folder = filedialog.askdirectory(title="选择输入文件夹")
        if folder:
            self.input_folder.set(folder)
            self.refresh_file_list()
    
    def refresh_file_list(self):
        """刷新文件列表"""
        self.file_listbox.delete(0, tk.END)
        
        input_dir = self.input_folder.get()
        if not os.path.exists(input_dir):
            self.status_var.set(f"文件夹不存在: {input_dir}")
            return
        
        supported_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff', '.tif', '.webp', '.ico'}
        image_files = []
        
        try:
            for filename in os.listdir(input_dir):
                if os.path.isfile(os.path.join(input_dir, filename)):
                    _, ext = os.path.splitext(filename.lower())
                    if ext in supported_extensions:
                        image_files.append(filename)
                        self.file_listbox.insert(tk.END, filename)
            
            self.status_var.set(f"找到 {len(image_files)} 个图片文件")
            
        except Exception as e:
            self.status_var.set(f"读取文件夹失败: {str(e)}")
    
    def start_conversion(self):
        """开始转换"""
        if self.file_listbox.size() == 0:
            messagebox.showwarning("警告", "没有找到可转换的图片文件！")
            return
        
        # 在新线程中执行转换
        thread = threading.Thread(target=self.convert_images_thread)
        thread.daemon = True
        thread.start()
    
    def convert_images_thread(self):
        """转换图片的线程函数"""
        try:
            input_dir = self.input_folder.get()
            output_format = self.output_format.get()
            quality = self.quality.get()
            
            # 创建输出文件夹
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_dir = os.path.join(output_format, f"converted_{timestamp}")
            os.makedirs(output_dir, exist_ok=True)
            
            # 获取文件列表
            files = [self.file_listbox.get(i) for i in range(self.file_listbox.size())]
            total_files = len(files)
            
            success_count = 0
            failed_count = 0
            
            for i, filename in enumerate(files):
                # 更新状态
                self.message_queue.put(('status', f"正在转换: {filename}"))
                self.message_queue.put(('progress', (i / total_files) * 100))
                
                input_path = os.path.join(input_dir, filename)
                name_without_ext = os.path.splitext(filename)[0]
                output_filename = f"{name_without_ext}.{output_format}"
                output_path = os.path.join(output_dir, output_filename)
                
                try:
                    with Image.open(input_path) as img:
                        # 处理颜色模式
                        if output_format in ['jpg', 'jpeg'] and img.mode in ('RGBA', 'LA'):
                            background = Image.new('RGB', img.size, (255, 255, 255))
                            if img.mode == 'RGBA':
                                background.paste(img, mask=img.split()[-1])
                            else:
                                background.paste(img, mask=img.split()[-1])
                            img = background
                        elif output_format == 'gif' and img.mode != 'P':
                            img = img.convert('P', palette=Image.ADAPTIVE)
                        
                        # 保存设置
                        save_kwargs = {}
                        if output_format in ['jpg', 'jpeg', 'webp']:
                            save_kwargs['quality'] = quality
                            save_kwargs['optimize'] = True
                        
                        img.save(output_path, format=output_format.upper(), **save_kwargs)
                        success_count += 1
                        
                except Exception as e:
                    failed_count += 1
                    print(f"转换失败 {filename}: {str(e)}")
            
            # 转换完成
            self.message_queue.put(('progress', 100))
            self.message_queue.put(('status', f"转换完成! 成功: {success_count}, 失败: {failed_count}"))
            self.message_queue.put(('complete', output_dir))
            
        except Exception as e:
            self.message_queue.put(('error', str(e)))
    
    def check_queue(self):
        """检查消息队列"""
        try:
            while True:
                msg_type, msg_data = self.message_queue.get_nowait()
                
                if msg_type == 'status':
                    self.status_var.set(msg_data)
                elif msg_type == 'progress':
                    self.progress_var.set(msg_data)
                elif msg_type == 'complete':
                    messagebox.showinfo("完成", f"转换完成！\n输出文件夹: {msg_data}")
                elif msg_type == 'error':
                    messagebox.showerror("错误", f"转换过程中出现错误: {msg_data}")
                    
        except queue.Empty:
            pass
        
        # 继续检查队列
        self.root.after(100, self.check_queue)
    
    def open_output_folder(self):
        """打开输出文件夹"""
        output_format = self.output_format.get()
        if os.path.exists(output_format):
            os.startfile(output_format)  # Windows
        else:
            messagebox.showinfo("提示", f"输出文件夹不存在: {output_format}")

def main():
    """主函数"""
    try:
        root = tk.Tk()
        app = ImageConverterGUI(root)
        root.mainloop()
    except Exception as e:
        messagebox.showerror("错误", f"程序启动失败: {str(e)}")

if __name__ == "__main__":
    main()