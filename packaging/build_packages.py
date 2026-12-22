from pathlib import Path
import zipfile, subprocess, shutil, os
root=Path(__file__).resolve().parent.parent
dest=root/'dist';dest.mkdir(exist_ok=True)
app=root/'build'/'Charis_Motion_AI.html'
if not app.exists(): subprocess.run(['python3',str(root/'build.py')],check=True)
shutil.copyfile(app,dest/app.name)
with zipfile.ZipFile(dest/'Charis_Motion_AI_Windows_Setup.zip','w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    z.write(app,'Charis_Motion_AI/Charis_Motion_AI.html')
    for f in (root/'packaging'/'windows').glob('*.cmd'):
        z.writestr('Charis_Motion_AI/'+f.name,f.read_text().replace('\n','\r\n'))
    z.write(root/'README.md','Charis_Motion_AI/START_HERE.md')
    z.write(root/'LICENSE','Charis_Motion_AI/LICENSE.txt')
deb=root/'build'/'deb'
if deb.exists():shutil.rmtree(deb)
for path in ['DEBIAN','usr/share/charis-motion-ai','usr/bin','usr/share/applications','usr/share/doc/charis-motion-ai']:
    (deb/path).mkdir(parents=True,exist_ok=True)
(deb/'DEBIAN/control').write_text("""Package: charis-motion-ai
Version: 0.1.0
Architecture: all
Maintainer: Charis Motion AI Project
Section: science
Priority: optional
Depends: xdg-utils
Description: Offline simulation-first robotic sorting research prototype
 Charis Motion AI uses an illustrative 3D projected cell, a deterministic
 task planner, simulated product classification and fault scenarios.
 No real robot interfaces and no network access.
""")
shutil.copyfile(app,deb/'usr/share/charis-motion-ai'/app.name)
shutil.copyfile(root/'README.md',deb/'usr/share/doc/charis-motion-ai/README.md')
shutil.copyfile(root/'LICENSE',deb/'usr/share/doc/charis-motion-ai/copyright')
launcher=deb/'usr/bin/charis-motion-ai'
launcher.write_text('#!/bin/sh\nexec xdg-open /usr/share/charis-motion-ai/Charis_Motion_AI.html\n');launcher.chmod(0o755)
(deb/'usr/share/applications/charis-motion-ai.desktop').write_text("""[Desktop Entry]
Version=1.0
Type=Application
Name=Charis Motion AI
Comment=Offline simulated robotic sorting lab
Exec=charis-motion-ai
Icon=applications-science
Terminal=false
Categories=Education;Science;Engineering;
""")
subprocess.run(['dpkg-deb','--root-owner-group','--build',str(deb),str(dest/'charis-motion-ai_0.1.0_all.deb')],check=True)
with zipfile.ZipFile(dest/'Charis_Motion_AI_Source_v0.1.0.zip','w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for p in [root/'README.md',root/'LICENSE',root/'CHANGELOG.md',root/'.gitignore',root/'build.py',*(root/'src').glob('*'),*(root/'tests').glob('*'),*(root/'packaging').rglob('*')]:
        if p.is_file(): z.write(p,'charis-motion-ai/'+str(p.relative_to(root)))
print('Built:',*[p.name for p in dest.iterdir()],sep='\n')
