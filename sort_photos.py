~import os
import re
import threading
from datetime import datetime
from pathlib import Path

# Библиотеки для графического интерфейса
import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import ttk

# Сторонние библиотеки для метаданных
from PIL import Image
from hachoir.metadata import extractMetadata
from hachoir.parser import createParser

MONTHS_RU = {
    1: "Январь", 2: "Февраль", 3: "Март", 4: "Апрель",
    5: "Май", 6: "Июнь", 7: "Июль", 8: "Август",
    9: "Сентябрь", 10: "Октябрь", 11: "Ноябрь", 12: "Декабрь"
}

def get_date_from_exif(file_path):
    try:
        with Image.open(file_path) as img:
            exif_data = img._getexif()
            if exif_data:
                date_str = exif_data.get(36867)
                if date_str:
                    return datetime.strptime(date_str.split()[0], '%Y:%m:%d')
    except Exception:
        pass
    return None

def get_date_from_video_metadata(file_path):
    try:
        filename = str(file_path)
        parser = createParser(filename)
        if parser:
            with parser:
                metadata = extractMetadata(parser)
                if metadata and metadata.has('creation_date'):
                    return metadata.get('creation_date')
    except Exception:
        pass
    return None

def get_date_from_filename(filename):
    match = re.search(r'(20\d{2})(0[1-9]|1[0-2])(0[1-9]|[12]\d|3[01])', filename)
    if match:
        year, month, day = map(int, match.groups())
        try:
            return datetime(year, month, day)
        except ValueError:
            pass
    return None

class PhotoSorterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Сортировщик медиа по датам")
        self.root.geometry("550x250")
        self.root.resizable(False, False)
        
        # Настройка стилей для современного вида
        style = ttk.Style()
        style.theme_use('vista') 
        
        # Элементы интерфейса
        # 1. Инструкция и выбор папки
        self.label_info = ttk.Label(root, text="Выберите папку с фотографиями и видео:", font=("Arial", 10))
        self.label_info.pack(pady=(20, 5), padx=20, anchor="w")
        
        self.frame_path = ttk.Frame(root)
        self.frame_path.pack(fill="x", padx=20, pady=5)
        
        self.entry_path = ttk.Entry(self.frame_path, font=("Arial", 10))
        self.entry_path.pack(side="left", fill="x", expand=True, padx=(0, 10))
        
        self.btn_browse = ttk.Button(self.frame_path, text="Обзор...", command=self.browse_folder)
        self.btn_browse.pack(side="right")
        
        # 2. Прогресс-бар и статус текстовой строкой
        self.progress_label = ttk.Label(root, text="Ожидание запуска...", font=("Arial", 9))
        self.progress_label.pack(pady=(20, 5), padx=20, anchor="w")
        
        self.progress_bar = ttk.Progressbar(root, orient="horizontal", mode="determinate")
        self.progress_bar.pack(fill="x", padx=20, pady=5)
        
        # 3. Кнопка Старт
        self.btn_start = ttk.Button(root, text="Начать сортировку", command=self.start_sorting_thread)
        self.btn_start.pack(pady=20)

    def browse_folder(self):
        folder_selected = filedialog.askdirectory()
        if folder_selected:
            self.entry_path.delete(0, tk.END)
            self.entry_path.insert(0, folder_selected)

    def start_sorting_thread(self):
        # Запускаем в отдельном потоке, чтобы графическое окно не зависало во время работы
        threading.Thread(target=self.sort_media_logic, daemon=True).start()

    def sort_media_logic(self):
        target_folder = self.entry_path.get()
        if not target_folder or not os.path.exists(target_folder):
            messagebox.showerror("Ошибка", "Указан неверный путь к папке!")
            return
            
        target_path = Path(target_folder)
        photo_extensions = {'.jpg', '.jpeg', '.png'}
        video_extensions = {'.mp4', '.mov', '.avi', '.mkv'}
        all_extensions = photo_extensions | video_extensions
        
        files_to_process = [
            f for f in target_path.iterdir() 
            if f.is_file() and f.suffix.lower() in all_extensions
        ]
        
        total_files = len(files_to_process)
        if total_files == 0:
            messagebox.showinfo("Внимание", "В выбранной папке нет подходящих файлов.")
            return
            
        # Блокируем элементы интерфейса на время работы
        self.btn_start.config(state="disabled")
        self.btn_browse.config(state="disabled")
        
        # Настройка шкалы прогресса
        self.progress_bar["maximum"] = total_files
        self.progress_bar["value"] = 0
        
        moved_count = 0
        
        for index, file_path in enumerate(files_to_process):
            # Обновляем текст статуса и ползунок
            self.progress_label.config(text=f"Обработка: {file_path.name} ({index + 1}/{total_files})")
            self.progress_bar["value"] = index + 1
            self.root.update_idletasks() # Принудительно обновляем окно
            
            date = None
            ext = file_path.suffix.lower()
            
            if ext in photo_extensions:
                date = get_date_from_exif(file_path)
            elif ext in video_extensions:
                date = get_date_from_video_metadata(file_path)
                
            if not date:
                date = get_date_from_filename(file_path.name)
                
            if not date:
                stat = file_path.stat()
                date = datetime.fromtimestamp(stat.st_mtime)
                
            month_name = MONTHS_RU[date.month]
            folder_name = f"{month_name} {date.year}"
            
            destination_dir = target_path / folder_name
            destination_dir.mkdir(exist_ok=True)
            
            try:
                file_path.rename(destination_dir / file_path.name)
                moved_count += 1
            except Exception:
                pass

        # Возвращаем интерфейс в рабочий режим
        self.btn_start.config(state="normal")
        self.btn_browse.config(state="normal")
        self.progress_label.config(text="Сортировка завершена!")
        
        messagebox.showinfo("Успех", f"Сортировка завершена!\nУспешно перенесено файлов: {moved_count}")

if __name__ == "__main__":
    root = tk.Tk()
    app = PhotoSorterApp(root)
    root.mainloop()