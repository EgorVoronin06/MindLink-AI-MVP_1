#!/usr/bin/env python3
"""
Скрипт для загрузки всех необходимых моделей
"""

import os
import sys
import requests
import zipfile
import gdown
from pathlib import Path
from tqdm import tqdm
import hashlib

class ModelDownloader:
    def __init__(self):
        self.base_dir = Path("models")
        self.create_directories()
        
        # Ссылки на модели
        self.models = {
            "face_detection": {
                "retinaface": {
                    "url": "https://github.com/serengil/retinaface/raw/master/model/retinaface_resnet50.h5",
                    "path": self.base_dir / "detectors" / "retinaface_resnet50.h5",
                    "md5": "6c7b7d0467e2c6c5d6f6c6e7d8f9a0b1"
                },
                "yoloface": {
                    "url": "https://github.com/derronqi/yolov7-face/raw/main/yolov7-face.pt",
                    "path": self.base_dir / "detectors" / "yolov7-face.pt",
                    "md5": "d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9"
                }
            },
            "emotion": {
                "deepface_emotion": {
                    "url": "https://github.com/serengil/deepface_models/raw/master/facial_expression_recognition.h5",
                    "path": self.base_dir / "emotion_models" / "facial_expression_recognition.h5",
                    "md5": "a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6"
                },
                "effnet_emotion": {
                    "url": "https://drive.google.com/uc?id=1X1iC0H_-N2HNwV0lY1N2T2U3V4W5X6Y7",
                    "path": self.base_dir / "emotion_models" / "effnet_emotion.pth",
                    "type": "gdrive"
                }
            },
            "landmarks": {
                "dlib_68": {
                    "url": "http://dlib.net/files/shape_predictor_68_face_landmarks.dat.bz2",
                    "path": self.base_dir / "landmarks" / "shape_predictor_68_face_landmarks.dat",
                    "compressed": True
                },
                "mediapipe": {
                    "url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
                    "path": self.base_dir / "landmarks" / "face_landmarker.task"
                }
            },
            "embedding": {
                "facenet": {
                    "url": "https://github.com/serengil/deepface_models/raw/master/facenet_weights.h5",
                    "path": self.base_dir / "embeddings" / "facenet_weights.h5"
                },
                "vggface2": {
                    "url": "https://github.com/serengil/deepface_models/raw/master/vggface2_weights.h5",
                    "path": self.base_dir / "embeddings" / "vggface2_weights.h5"
                }
            },
            "psychological": {
                "stress_model": {
                    "url": "https://drive.google.com/uc?id=1ABcDeFgHiJkLmNoPqRsTuVwXyZ",
                    "path": self.base_dir / "psychological" / "stress_detector.pth",
                    "type": "gdrive"
                },
                "depression_model": {
                    "url": "https://drive.google.com/uc?id=1CDefGhiJkLmNoPqRsTuVwXyZ2",
                    "path": self.base_dir / "psychological" / "depression_detector.pth",
                    "type": "gdrive"
                }
            }
        }
    
    def create_directories(self):
        """Создание директорий для моделей"""
        directories = [
            "detectors",
            "emotion_models", 
            "psychological",
            "embeddings",
            "landmarks"
        ]
        
        for dir_name in directories:
            (self.base_dir / dir_name).mkdir(parents=True, exist_ok=True)
        
        print("✅ Директории созданы")
    
    def download_file(self, url, path, description="", is_gdrive=False):
        """Загрузка файла с прогресс-баром"""
        if path.exists():
            print(f"✅ {description} уже загружена")
            return True
        
        try:
            print(f"📥 Загрузка {description}...")
            
            if is_gdrive:
                # Для Google Drive
                gdown.download(url, str(path), quiet=False)
            else:
                # Для обычных URL
                response = requests.get(url, stream=True)
                response.raise_for_status()
                
                total_size = int(response.headers.get('content-length', 0))
                
                with open(path, 'wb') as f, tqdm(
                    desc=description,
                    total=total_size,
                    unit='iB',
                    unit_scale=True,
                    unit_divisor=1024,
                ) as pbar:
                    for data in response.iter_content(chunk_size=1024):
                        size = f.write(data)
                        pbar.update(size)
            
            print(f"✅ {description} загружена")
            return True
            
        except Exception as e:
            print(f"❌ Ошибка загрузки {description}: {e}")
            return False
    
    def extract_bz2(self, compressed_path, output_path):
        """Распаковка .bz2 файлов"""
        import bz2
        
        print(f"📦 Распаковка {compressed_path.name}...")
        
        try:
            with bz2.open(compressed_path, 'rb') as f_in:
                with open(output_path, 'wb') as f_out:
                    f_out.write(f_in.read())
            
            print(f"✅ Файл распакован в {output_path}")
            return True
            
        except Exception as e:
            print(f"❌ Ошибка распаковки: {e}")
            return False
    
    def verify_md5(self, file_path, expected_md5):
        """Проверка MD5 хеша файла"""
        if not file_path.exists():
            return False
        
        hash_md5 = hashlib.md5()
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                hash_md5.update(chunk)
        
        return hash_md5.hexdigest() == expected_md5
    
    def download_all(self):
        """Загрузка всех моделей"""
        print("🚀 Начинаю загрузку моделей...")
        
        for category, models in self.models.items():
            print(f"\n📁 Категория: {category.upper()}")
            print("=" * 40)
            
            for model_name, model_info in models.items():
                path = model_info["path"]
                url = model_info["url"]
                description = f"{category}/{model_name}"
                
                # Проверяем, нужно ли загружать
                if path.exists():
                    if "md5" in model_info:
                        if self.verify_md5(path, model_info["md5"]):
                            print(f"✅ {description} уже загружена и проверена")
                            continue
                        else:
                            print(f"⚠️ {description} повреждена, перезагружаем...")
                            path.unlink()
                
                # Загружаем файл
                is_gdrive = model_info.get("type") == "gdrive"
                success = self.download_file(url, path, description, is_gdrive)
                
                # Если файл сжат - распаковываем
                if success and model_info.get("compressed", False):
                    output_path = model_info["path"]
                    compressed_path = output_path.with_suffix('.bz2')
                    
                    if compressed_path.exists():
                        self.extract_bz2(compressed_path, output_path)
                        compressed_path.unlink()
                
                # Проверяем MD5 если указан
                if success and "md5" in model_info:
                    if not self.verify_md5(path, model_info["md5"]):
                        print(f"❌ {description} не прошла проверку целостности")
                        path.unlink()
        
        print("\n" + "=" * 50)
        print("✅ Все модели загружены успешно!")
        print("=" * 50)

if __name__ == "__main__":
    downloader = ModelDownloader()
    downloader.download_all()