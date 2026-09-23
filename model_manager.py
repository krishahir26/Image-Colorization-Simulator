import os
import requests

MODELS_DIR = "models"

ASSETS = {
    "prototxt": {
        "filename": "colorization_deploy_v2.prototxt",
        "primary_url": "https://mirror.opencv.ai/colorization_deploy_v2.prototxt",
        "fallback_url": None
    },
    "caffemodel": {
        "filename": "colorization_release_v2.caffemodel",
        "primary_url": "https://mirror.opencv.ai/colorization_release_v2.caffemodel",
        "fallback_url": "https://huggingface.co/chen0414/colorization_release_v2/resolve/main/colorization_release_v2.caffemodel?download=true"
    },
    "points": {
        "filename": "pts_in_hull.npy",
        "primary_url": "https://raw.githubusercontent.com/richzhang/colorization/master/colorization/resources/pts_in_hull.npy",
        "fallback_url": None
    }
}

def download_file(url, destination, progress_callback=None, timeout=30):
    part_dest = destination + ".part"
    try:
        response = requests.get(url, stream=True, timeout=timeout)
        response.raise_for_status()
        
        total_size = int(response.headers.get('content-length', 0))
        block_size = 8192
        downloaded_size = 0
        
        with open(part_dest, 'wb') as f:
            for chunk in response.iter_content(chunk_size=block_size):
                if chunk:
                    f.write(chunk)
                    downloaded_size += len(chunk)
                    if progress_callback and total_size > 0:
                        progress = min(1.0, downloaded_size / total_size)
                        progress_callback(progress)
        
        os.rename(part_dest, destination)
        return True
    except Exception as e:
        if os.path.exists(part_dest):
            os.remove(part_dest)
        raise e

def ensure_models(progress_callback=None):
    os.makedirs(MODELS_DIR, exist_ok=True)
    paths = {}
    
    for key, asset in ASSETS.items():
        dest = os.path.join(MODELS_DIR, asset["filename"])
        paths[key] = dest
        
        if os.path.exists(dest) and os.path.getsize(dest) > 0:
            continue
            
        # Needs download
        if progress_callback:
            progress_callback(0.0, f"Downloading {asset['filename']}...")
            
        try:
            download_file(asset["primary_url"], dest, lambda p: progress_callback(p, f"Downloading {asset['filename']}...") if progress_callback else None)
        except Exception as e:
            if asset["fallback_url"]:
                if progress_callback:
                    progress_callback(0.0, f"Primary failed. Fallback for {asset['filename']}...")
                try:
                    download_file(asset["fallback_url"], dest, lambda p: progress_callback(p, f"Downloading {asset['filename']} (fallback)...") if progress_callback else None)
                except Exception as fallback_e:
                    raise Exception(f"Failed to download {asset['filename']}: {fallback_e}")
            else:
                raise Exception(f"Failed to download {asset['filename']}: {e}")
                
    return paths
