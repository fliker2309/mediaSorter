# Media Sorter / Сортировщик медиа по датам

[English](#english) | [Русский](#русский)

---

## English

A simple and efficient desktop application with a Graphical User Interface (GUI) designed to automatically organize your photo and video archives. 

The program scans the selected folder, extracts the actual creation date from the files, and automatically moves them into subfolders like `May 2022`, `December 2025`, etc.

### ✨ Features
* 📸 **Smart Photo Analysis:** Extracts the original shooting date from EXIF metadata for images (`.jpg`, `.jpeg`, `.png`).
* 🎥 **Video Support:** Parses internal metadata (`creation_date`) for video files (`.mp4`, `.mov`, `.avi`, `.mkv`).
* 🔍 **Fallback Algorithms:** If metadata is missing, the program searches for a date pattern in the filename (e.g., `IMG_20260630_*`) or uses the file's last modified date.
* ⏳ **Visual Progress:** A clear, real-time progress bar shows the current status.
* 🧵 **Asynchronous Execution:** Sorting runs in a separate thread, keeping the GUI responsive and preventing crashes.

### 🚀 How to Run (For Users)
You can download the pre-compiled `MediaSorter.exe` from the **Releases** section on the right side of this GitHub page. Run it on any Windows system—no Python installation required.

### 🛠 Running from Source (For Developers)
1. Clone the repository.
2. Install the required dependencies:
   bash
   pip install -r requirements.txt

3. Run the application
   bash
   python sort_photos.py

## Русский
Простая и эффективная программа для ПК с графическим интерфейсом (GUI), созданная для автоматического наведения порядка в ваших фото- и видеоархивах.

Программа сканирует выбранную директорию, извлекает реальную дату съёмки и автоматически раскладывает файлы по подпапкам вида Май 2022, Декабрь 2025 и т.д.

✨ Особенности
📸 Умный анализ фото: Извлекает оригинальную дату съёмки из EXIF-метаданных для изображений (.jpg, .jpeg, .png).

🎥 Поддержка видео: Парсит внутренние метаданные (creation_date) для видеофайлов (.mp4, .mov, .avi, .mkv).

🔍 Резервные алгоритмы: Если метаданные стерты, программа ищет паттерн даты в названии файла (например, IMG_20260630_*) или использует системную дату изменения файла.

⏳ Визуальный прогресс: Наглядный индикатор выполнения процесса в реальном времени.

🧵 Стабильность: Сортировка выполняется в отдельном потоке, поэтому графическое окно программы не зависает.

🚀 Как запустить (Для пользователей)
Вы можете скачать готовый скомпилированный файл MediaSorter.exe из раздела Releases (Релизы) в правой части этой страницы. Программа работает на Windows без необходимости устанавливать Python.

🛠 Запуск из исходного кода (Для разработчиков)
Клонируйте репозиторий.

Установите необходимые зависимости:
bash
pip install -r requirements.txt
запустите скрипт 
python sort_photos.py

