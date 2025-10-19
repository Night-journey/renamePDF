import os
import sys
import zipfile
import urllib.request
import subprocess

def download_poppler():
    """下载并安装Poppler"""
    print("开始下载Poppler...")
    
    # Poppler下载URL（使用最新版本）
    poppler_url = "https://github.com/oschwartz10612/poppler-windows/releases/download/v24.08.0-0/Release-24.08.0-0.zip"
    poppler_zip_path = "poppler.zip"
    poppler_install_path = os.path.join(os.path.expanduser("~"), "poppler")
    
    try:
        # 下载Poppler
        print(f"正在从 {poppler_url} 下载Poppler...")
        urllib.request.urlretrieve(poppler_url, poppler_zip_path)
        print("下载完成")
        
        # 创建安装目录
        if not os.path.exists(poppler_install_path):
            os.makedirs(poppler_install_path)
            print(f"创建目录: {poppler_install_path}")
        
        # 解压文件
        print("正在解压文件...")
        with zipfile.ZipFile(poppler_zip_path, 'r') as zip_ref:
            zip_ref.extractall(poppler_install_path)
        print("解压完成")
        
        # 删除ZIP文件
        os.remove(poppler_zip_path)
        print("已删除临时文件")
        
        # 添加到环境变量
        poppler_bin_path = os.path.join(poppler_install_path, "poppler-24.08.0", "Library", "bin")
        add_to_path(poppler_bin_path)
        
        print(f"Poppler已成功安装到 {poppler_install_path}")
        print("请重新启动命令提示符或PowerShell以使环境变量更改生效")
        
        return True, poppler_bin_path
    except Exception as e:
        print(f"安装Poppler时出错: {e}")
        return False, None

def add_to_path(path_to_add):
    """将路径添加到系统环境变量PATH"""
    try:
        import winreg
        
        # 获取当前PATH环境变量
        key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SYSTEM\CurrentControlSet\Control\Session Manager\Environment", 0, winreg.KEY_ALL_ACCESS)
        path_value, _ = winreg.QueryValueEx(key, "Path")
        
        # 检查路径是否已存在
        if path_to_add not in path_value:
            # 添加新路径
            new_path_value = path_value + ";" + path_to_add
            winreg.SetValueEx(key, "Path", 0, winreg.REG_EXPAND_SZ, new_path_value)
            winreg.CloseKey(key)
            
            # 通知系统环境变量已更改
            from ctypes import windll
            windll.user32.SendMessageTimeoutW(0xFFFF, 0x001A, 0, "Environment", 0, 5000, None)
            
            print(f"已将 {path_to_add} 添加到系统PATH环境变量")
        else:
            print(f"{path_to_add} 已在系统PATH环境变量中")
    except Exception as e:
        print(f"添加到PATH环境变量时出错: {e}")
        print("请手动将以下路径添加到系统PATH环境变量:")
        print(path_to_add)

if __name__ == "__main__":
    download_poppler()