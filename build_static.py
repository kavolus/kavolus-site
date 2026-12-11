import re, os, shutil, zipfile
D = os.path.dirname(os.path.abspath(__file__))
os.chdir(D)
SND_CSS = """
#snd{position:absolute;right:max(20px,3vw);bottom:max(20px,3vw);z-index:5;display:flex;align-items:center;gap:10px;padding:11px 18px;border:1px solid rgba(255,255,255,.55);border-radius:999px;background:rgba(0,0,0,.28);color:#fff;font:500 12px/1 Inter,system-ui,sans-serif;letter-spacing:.18em;text-transform:uppercase;cursor:pointer;backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px);transition:background .2s,opacity .6s}
#snd:hover{background:rgba(0,0,0,.5)}
#snd .ic{width:14px;height:14px;display:inline-block;background:currentColor;-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M3 9v6h4l5 5V4L7 9H3zm13.5 3A4.5 4.5 0 0 0 14 8v8a4.5 4.5 0 0 0 2.5-4zM14 3.2v2.1a7 7 0 0 1 0 13.4v2.1a9 9 0 0 0 0-17.6z'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M3 9v6h4l5 5V4L7 9H3zm13.5 3A4.5 4.5 0 0 0 14 8v8a4.5 4.5 0 0 0 2.5-4zM14 3.2v2.1a7 7 0 0 1 0 13.4v2.1a9 9 0 0 0 0-17.6z'/%3E%3C/svg%3E") center/contain no-repeat}
#snd.on .ic{-webkit-mask-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M3 9v6h4l5 5V4L7 9H3zm13 3l3-3 1.4 1.4L17.4 13.4l3 3L19 17.8l-3-3-3 3-1.4-1.4 3-3-3-3L13 9l3 3z'/%3E%3C/svg%3E");mask-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M3 9v6h4l5 5V4L7 9H3zm13 3l3-3 1.4 1.4L17.4 13.4l3 3L19 17.8l-3-3-3 3-1.4-1.4 3-3-3-3L13 9l3 3z'/%3E%3C/svg%3E")}
"""
SND_JS = """<script>(function(){var v=document.getElementById('herovid'),b=document.getElementById('snd');if(!v||!b)return;
function label(){var on=!v.muted;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on);b.setAttribute('aria-label',on?'Turn sound off':'Turn sound on');b.querySelector('.tx').textContent=on?'Sound off':'Sound on'}
function unmute(){v.muted=false;v.volume=1;var p=v.play();if(p&&p.catch)p.catch(function(){v.muted=true;label()});label()}
b.addEventListener('click',function(e){e.stopPropagation();if(v.muted)unmute();else{v.muted=true;label()}});
var armed=true;function first(e){if(!armed)return;armed=false;if(b.contains(e.target))return;unmute()}
['pointerdown','keydown','touchstart'].forEach(function(t){document.addEventListener(t,first,{once:false,passive:true})});
document.addEventListener('visibilitychange',function(){if(document.hidden&&!v.muted){v.muted=true;label()}});
// try autoplay with sound (works if the visitor has engaged with the site before)
var t=v.play();v.muted=false;var q=v.play();if(q&&q.catch)q.catch(function(){v.muted=true;v.play();label()});setTimeout(label,400);
})();</script>"""
b = open('body.html').read()
b = re.sub(r'<iframe class="vid".*?</iframe>',
           '<video id="herovid" class="vid ok" autoplay muted loop playsinline preload="auto" poster="poster.jpg" aria-hidden="true" tabindex="-1"><source src="hero.mp4" type="video/mp4"></video><button id="snd" type="button" aria-label="Turn sound on" aria-pressed="false"><span class="ic"></span><span class="tx">Sound on</span></button>',
           b, flags=re.S)
css = open('site.css').read()
css += SND_CSS
css += "\nvideo.vid{position:absolute;top:0;left:0;width:100%;height:100%;min-width:0;min-height:0;transform:none;object-fit:cover;opacity:1;border:0;pointer-events:none}\n"
h = open('inject-header.html').read()
seo = h[:h.index('<style')]
page = ('<!doctype html><html lang="en" class="sk-on"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>Stephen Kavolus | Founder, imtuitive &amp; Better Prep Surgery | Brooklyn</title>\n'
        + seo + '<style>' + css + '</style></head><body>' + b + SND_JS + '</body></html>')
os.makedirs('public', exist_ok=True)
open('public/index.html', 'w').write(page)
shutil.copy('hero.mp4', 'public/hero.mp4')
shutil.copy('poster.jpg', 'public/poster.jpg')
shutil.copy('og.png', 'public/og.png')
shutil.copy('sitemap.xml', 'public/sitemap.xml')
shutil.copy('robots.txt', 'public/robots.txt')
if os.path.exists('site.zip'):
    os.remove('site.zip')
with zipfile.ZipFile('site.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for f in ('index.html', 'hero.mp4', 'poster.jpg', 'og.png', 'sitemap.xml', 'robots.txt'):
        z.write('public/' + f, f)
print(len(page), 'vimeo' in page, os.path.getsize('site.zip'))
