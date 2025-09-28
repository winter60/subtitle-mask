import json
import os
from pathlib import Path

class Config:
    def __init__(self):
        self.config_dir = Path.home() / '.subtitle_mask'
        self.config_file = self.config_dir / 'config.json'
        self.default_config = {
            'window': {
                'width': 400,
                'height': 100,
                'x': 500,
                'y': 300,
                'opacity': 80,  # 透明度（0-255）
                'blur_opacity': 200,  # 模糊时的透明度
                'blur_layers': 10,  # 模糊层数
                'edge_size': 10  # 边缘检测大小
            },
            'hotkeys': {
                'exit': 'Escape',
                'toggle_blur': 'B',
                'increase_opacity': 'Plus',
                'decrease_opacity': 'Minus'
            },
            'appearance': {
                'border_color': [255, 255, 255, 60],  # RGBA
                'background_color': [0, 0, 0]  # RGB
            }
        }
        self.config = self.load_config()

    def load_config(self):
        """加载配置文件"""
        if not self.config_dir.exists():
            self.config_dir.mkdir(parents=True)

        if self.config_file.exists():
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    loaded_config = json.load(f)
                    # 合并默认配置和加载的配置
                    return self.merge_configs(self.default_config, loaded_config)
            except Exception as e:
                print(f"加载配置文件失败: {e}")
                return self.default_config.copy()
        else:
            self.save_config(self.default_config)
            return self.default_config.copy()

    def merge_configs(self, default, loaded):
        """合并配置，确保所有必需的键都存在"""
        merged = default.copy()
        for key, value in loaded.items():
            if key in merged:
                if isinstance(merged[key], dict) and isinstance(value, dict):
                    merged[key] = self.merge_configs(merged[key], value)
                else:
                    merged[key] = value
            else:
                merged[key] = value
        return merged

    def save_config(self, config=None):
        """保存配置到文件"""
        if config is None:
            config = self.config

        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(config, f, indent=4, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"保存配置文件失败: {e}")
            return False

    def get(self, key_path, default=None):
        """获取配置值，支持嵌套键如 'window.width'"""
        keys = key_path.split('.')
        value = self.config
        for key in keys:
            if isinstance(value, dict) and key in value:
                value = value[key]
            else:
                return default
        return value

    def set(self, key_path, value):
        """设置配置值，支持嵌套键"""
        keys = key_path.split('.')
        config = self.config

        for key in keys[:-1]:
            if key not in config:
                config[key] = {}
            config = config[key]

        config[keys[-1]] = value
        self.save_config()