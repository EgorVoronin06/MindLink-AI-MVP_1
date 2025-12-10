#!/usr/bin/env python3
"""
Скрипт для проверки установки всех компонентов
"""

import sys
import importlib
import subprocess
from pathlib import Path

REQUIRED_PACKAGES = [
    "torch",
    "torchvision", 
    "tensorflow",
    "keras",
    "opencv-python",
    "deepface",
    "dlib",
    "mediapipe",
    "retina-face",
    "transformers",
    "spacy",
    "nltk",
    "fastapi",
    "uvicorn",
    "sqlalchemy",
    "redis",
    "pydantic",
    "numpy",
    "pandas",
    "scikit-learn",
    "scikit-image"
]

REQUIRED_FILES = [
    "models/detectors/.gitkeep",
    "models/emotion_models/.gitkeep",
    "models/psychological/.gitkeep",
    "models/embeddings/.gitkeep",
    "config/config.yaml",
    ".env"
]

def check_python_version():
    """Проверка версии Python"""
    version = sys.version_info
    print(f"Python версия: {version.major}.{version.minor}.{version.micro}")
    
    if version.major == 3 and version.minor >= 11:
        print("✅ Версия Python удовлетворяет требованиям")
        return True
    else:
        print("❌ Требуется Python 3.11 или выше")
        return False

def check_packages():
    """Проверка установленных пакетов"""
    print("\n📦 Проверка установленных пакетов:")
    print("-" * 40)
    
    missing_packages = []
    
    for package in REQUIRED_PACKAGES:
        try:
            module = importlib.import_module(package)
            version = getattr(module, "__version__", "версия неизвестна")
            print(f"✅ {package:20} {version}")
        except ImportError:
            print(f"❌ {package:20} не установлен")
            missing_packages.append(package)
    
    return missing_packages

def check_files():
    """Проверка наличия необходимых файлов"""
    print("\n📄 Проверка необходимых файлов:")
    print("-" * 40)
    
    missing_files = []
    
    for file_path in REQUIRED_FILES:
        path = Path(file_path)
        if path.exists():
            print(f"✅ {file_path}")
        else:
            print(f"❌ {file_path} не найден")
            missing_files.append(file_path)
    
    return missing_files

def check_database():
    """Проверка подключения к базе данных"""
    print("\n🗄️ Проверка подключения к базе данных:")
    print("-" * 40)
    
    try:
        import psycopg2
        from sqlalchemy import create_engine
        
        # Попытка подключения к PostgreSQL
        engine = create_engine("postgresql://psycho_user:psycho_pass_2024@localhost:5432/psycho_analysis")
        with engine.connect() as conn:
            result = conn.execute("SELECT version();")
            version = result.fetchone()[0]
            print(f"✅ PostgreSQL: {version}")
        
        return True
    except Exception as e:
        print(f"❌ Ошибка подключения к базе данных: {e}")
        return False

def check_gpu():
    """Проверка доступности GPU"""
    print("\n🎮 Проверка доступности GPU:")
    print("-" * 40)
    
    try:
        import torch
        if torch.cuda.is_available():
            gpu_count = torch.cuda.device_count()
            gpu_name = torch.cuda.get_device_name(0)
            print(f"✅ Доступно GPU: {gpu_count} ({gpu_name})")
            
            # Проверка памяти
            memory_total = torch.cuda.get_device_properties(0).total_memory / 1e9
            print(f"   Общая память: {memory_total:.1f} GB")
            return True
        else:
            print("⚠️ GPU не доступно, будет использоваться CPU")
            return False
    except Exception as e:
        print(f"❌ Ошибка проверки GPU: {e}")
        return False

def run_quick_test():
    """Быстрый тест основных функций"""
    print("\n🧪 Быстрый тест основных функций:")
    print("-" * 40)
    
    tests_passed = 0
    tests_failed = 0
    
    # Тест 1: Импорт основных модулей
    try:
        import cv2
        import numpy as np
        print("✅ Импорт OpenCV и NumPy")
        tests_passed += 1
    except Exception as e:
        print(f"❌ Ошибка импорта: {e}")
        tests_failed += 1
    
    # Тест 2: Проверка версии PyTorch
    try:
        import torch
        print(f"✅ PyTorch версия: {torch.__version__}")
        tests_passed += 1
    except Exception as e:
        print(f"❌ Ошибка PyTorch: {e}")
        tests_failed += 1
    
    # Тест 3: Проверка версии TensorFlow
    try:
        import tensorflow as tf
        print(f"✅ TensorFlow версия: {tf.__version__}")
        tests_passed += 1
    except Exception as e:
        print(f"❌ Ошибка TensorFlow: {e}")
        tests_failed += 1
    
    # Тест 4: Проверка DeepFace
    try:
        from deepface import DeepFace
        print("✅ DeepFace импортирован")
        tests_passed += 1
    except Exception as e:
        print(f"❌ Ошибка DeepFace: {e}")
        tests_failed += 1
    
    return tests_passed, tests_failed

def main():
    """Основная функция проверки"""
    print("🔍 Проверка установки AI Psycho Analysis System")
    print("=" * 50)
    
    all_checks_passed = True
    
    # Проверка версии Python
    if not check_python_version():
        all_checks_passed = False
    
    # Проверка пакетов
    missing_packages = check_packages()
    if missing_packages:
        print(f"\n⚠️ Отсутствуют пакеты: {', '.join(missing_packages)}")
        print("   Установите их командой: pip install " + " ".join(missing_packages))
        all_checks_passed = False
    
    # Проверка файлов
    missing_files = check_files()
    if missing_files:
        print(f"\n⚠️ Отсутствуют файлы: {', '.join(missing_files)}")
        all_checks_passed = False
    
    # Проверка базы данных
    if not check_database():
        print("\n⚠️ База данных не доступна. Запустите: docker-compose up -d postgres")
        all_checks_passed = False
    
    # Проверка GPU
    check_gpu()
    
    # Быстрый тест
    passed, failed = run_quick_test()
    
    print("\n" + "=" * 50)
    print("📊 ИТОГИ ПРОВЕРКИ:")
    print("=" * 50)
    
    if all_checks_passed and failed == 0:
        print("🎉 Все проверки пройдены успешно!")
        print("🚀 Система готова к работе!")
        
        # Запуск тестового анализа
        print("\n🧪 Запуск тестового анализа...")
        try:
            # Создаем тестовое изображение
            import cv2
            import numpy as np
            
            test_image = np.zeros((224, 224, 3), dtype=np.uint8)
            cv2.imwrite("test_face.jpg", test_image)
            print("✅ Тестовое изображение создано")
            
            # Импортируем и тестируем основной пайплайн
            sys.path.append('.')
            from main import FacePsychoAnalysisPipeline
            
            pipeline = FacePsychoAnalysisPipeline()
            result = pipeline.analyze("test_face.jpg")
            
            print("✅ Тестовый анализ выполнен успешно")
            print(f"   Уверенность: {result['step_5_final_decision']['confidence']:.2%}")
            
            # Удаляем тестовое изображение
            import os
            os.remove("test_face.jpg")
            
        except Exception as e:
            print(f"⚠️ Тестовый анализ не удался: {e}")
    
    else:
        print("⚠️ Обнаружены проблемы:")
        if missing_packages:
            print(f"   - Отсутствуют пакеты: {len(missing_packages)}")
        if missing_files:
            print(f"   - Отсутствуют файлы: {len(missing_files)}")
        if failed > 0:
            print(f"   - Не пройдены тесты: {failed}")
        
        print("\n🔧 Для решения проблем:")
        print("   1. Запустите: python scripts/setup_dev_env.sh")
        print("   2. Проверьте настройки в .env и config/config.yaml")
        print("   3. Запустите Docker: docker-compose up -d")
    
    print("\n" + "=" * 50)

if __name__ == "__main__":
    main()