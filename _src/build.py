# python3 build.py  -> index.html. להחלפת התמונה: מחליפים את hero.jpg. אם יש loop.mp4, הרקע הופך לסרטון
import re,base64,glob,os
b=lambda p,m:f"data:{m};base64,"+base64.b64encode(open(p,'rb').read()).decode()
s=open('src.html',encoding='utf-8').read()
img=b('hero.jpg','image/jpeg')
bg=f'<video class="bg" autoplay muted loop playsinline poster="{img}" aria-hidden="true" src="loop.mp4"></video>' if os.path.exists('loop.mp4') else f'<img class="bg" src="{img}" alt="דוד יוחנן">'
s=s.replace('{{BG}}',bg)
s=re.sub(r'\{\{F:([\w-]+)\}\}',lambda m:b(glob.glob(f'/home/claude/david/f/*/package/files/{m[1]}-normal.woff2')[0],'font/woff2'),s)
open('index.html','w',encoding='utf-8').write(s);print(len(s)//1024,'KB')
