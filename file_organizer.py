import os
import shutil
import pathlib
import sys

CAT_FOLDERS = {

    "images": [
        ".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".webp", ".svg", ".ico", ".heic"
    ],
    "documents": [
        ".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt"
    ],
    "spreadsheets": [
        ".xls", ".xlsx", ".csv", ".ods"
    ],
    "presentations": [
        ".ppt", ".pptx", ".odp"
    ],
    "videos": [
        ".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm", ".mpeg"
    ],
    "audio": [
        ".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a"
    ],
    "archives": [
        ".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz"
    ],
    "code": [
        ".py", ".js", ".ts", ".java", ".c", ".cpp", ".cs", ".html", ".css",
        ".php", ".rb", ".go", ".rs", ".swift", ".kt", ".sh", ".bat"
    ],
    "executables": [
        ".exe", ".msi", ".apk", ".app", ".deb", ".rpm"
    ],
    "data": [
        ".json", ".xml", ".yaml", ".yml", ".ini", ".env", ".db", ".sqlite"
    ],
    "game_assets": [
        ".unity", ".asset", ".pak", ".sav"
    ],
    "fonts": [
        ".ttf", ".otf", ".woff", ".woff2"
    ],
    "design": [
        ".psd", ".ai", ".xd", ".fig", ".sketch"
    ],
    "ebooks": [
        ".epub", ".mobi", ".azw3"
    ],
    "logs": [
        ".log"
    ],

    "security": [
        ".pem", ".key", ".crt", ".csr"
    ]
}

MAINPATH = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path.cwd()
FILENAME = pathlib.Path(__file__).name

def moveToFolder(src: pathlib.Path, dst: pathlib.Path):
    if not os.path.exists(dst):
        os.mkdir(dst)
    shutil.move(src, dst)

def organizeFiles():

    dirFileList = [
        something
        for something in os.listdir(MAINPATH) 
        if (MAINPATH / something).is_file()
    ]

    for i, file in enumerate(dirFileList, start= 1):

        if file == FILENAME:
            continue

        filePath = MAINPATH / file
        fileMoved = False

        for category in CAT_FOLDERS:
            if filePath.suffix in CAT_FOLDERS[category]:
                moveToFolder(filePath, MAINPATH / category)
                fileMoved = True
                break
            
        if not fileMoved:
            moveToFolder(filePath, MAINPATH / "others")
            fileMoved = True
        
        print(f"Organizing {i} / {len(dirFileList)}", end= "\r", flush= True)
    print("File organization completed!")



if __name__ == "__main__":
    organizeFiles()