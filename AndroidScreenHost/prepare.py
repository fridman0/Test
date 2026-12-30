from pathlib import Path
import re, subprocess
root=Path(__file__).resolve().parent
repo=root/'external/moonlight-host-android'
if not repo.exists():
    subprocess.run(['git','clone','--recursive','https://github.com/rasulnurmamedow/moonlight-host-android.git',str(repo)],check=True)
def package(name):
    f=next((repo/'moonlighthost').rglob(name+'.java'))
    return re.search(r'package\s+([\w.]+)\s*;',f.read_text()).group(1)
p=root/'app/src/main/java/local/screenhost/MainActivity.java'
p.write_text(p.with_suffix('.java.template').read_text().replace('HOST_PACKAGE',package('MoonlightHost')).replace('SURFACE_PACKAGE',package('SurfaceListener')))
