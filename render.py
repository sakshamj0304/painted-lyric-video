import sys,base64,subprocess,threading,http.server,functools
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='web')); threading.Thread(target=srv.serve_forever,daemon=True).start()
def frame(p,t,q=.95): return base64.b64decode(p.evaluate(f"(renderFrame({t}),cv.toDataURL('image/jpeg',{q}).split(',')[1])"))
with sync_playwright() as pw:
    b=pw.chromium.launch(channel='chrome',headless=True); p=b.new_page(); p.on('pageerror',lambda e:print('ERR',e))
    p.goto(f'http://127.0.0.1:{srv.server_port}/index.html'); p.evaluate('init()')
    if sys.argv[1]=='stills':
        for t in sys.argv[2:]: open(f'st_{float(t):06.2f}.jpg','wb').write(frame(p,float(t)))
    else:
        a,z,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        f=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
        for i in range(a,z):
            f.stdin.write(frame(p,i/30))
            if i%150==0: print(i,flush=True)
        f.stdin.close(); f.wait()
    b.close()
