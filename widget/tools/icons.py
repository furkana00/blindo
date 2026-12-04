import os,sys
OUT=sys.argv[1]; KART=len(sys.argv)>2 and sys.argv[2]=='kart'; os.makedirs(OUT,exist_ok=True)
DEFS='''<defs>
<linearGradient id="iv" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#F6E7CB"/><stop offset=".55" stop-color="#EAD3AC"/><stop offset="1" stop-color="#C9A877"/></linearGradient>
<linearGradient id="ivb" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#E9D3AE"/><stop offset="1" stop-color="#BE9C6C"/></linearGradient>
<linearGradient id="gd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F0C04A"/><stop offset="1" stop-color="#C8921E"/></linearGradient>
<linearGradient id="gt" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#D9A42A"/><stop offset="1" stop-color="#A9761A"/></linearGradient>
%s
</defs>'''
SLOTS={
 'sabah':('<radialGradient id="bg" cx=".25" cy=".15" r="1"><stop offset="0" stop-color="#3E4A2E"/><stop offset=".45" stop-color="#1E3326"/><stop offset="1" stop-color="#12201A"/></radialGradient>',
   '<circle cx="420" cy="96" r="34" fill="#F2C46A" opacity=".9"/><g stroke="#F2C46A" stroke-width="7" stroke-linecap="round" opacity=".75"><path d="M420 42v-14M474 96h14M458 58l10-10M382 58l-10-10M458 134l10 10"/></g>'),
 'ogle':('<radialGradient id="bg" cx=".75" cy=".1" r="1"><stop offset="0" stop-color="#2F5A45"/><stop offset=".5" stop-color="#1F3A2C"/><stop offset="1" stop-color="#142519"/></radialGradient>',
   '<circle cx="420" cy="92" r="30" fill="#F7DA7A"/><g stroke="#F7DA7A" stroke-width="7" stroke-linecap="round"><path d="M420 44v-16M420 140v16M372 92h-16M468 92h16M386 58l-11-11M454 58l11-11M386 126l-11 11M454 126l11 11"/></g>'),
 'aksam':('<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5A3A2A"/><stop offset=".45" stop-color="#2A2E22"/><stop offset="1" stop-color="#14221A"/></linearGradient>',
   '<clipPath id="hz"><rect x="360" y="40" width="120" height="84"/></clipPath><circle cx="420" cy="124" r="40" fill="#E0905A" clip-path="url(#hz)"/><path d="M362 124h116" stroke="#E0905A" stroke-width="6" stroke-linecap="round" opacity=".7"/><path d="M380 140h80" stroke="#E0905A" stroke-width="6" stroke-linecap="round" opacity=".4"/>'),
 'gece':('<radialGradient id="bg" cx=".8" cy=".1" r="1.1"><stop offset="0" stop-color="#1D2C3A"/><stop offset=".5" stop-color="#14211E"/><stop offset="1" stop-color="#0C1612"/></radialGradient>',
   '<path d="M430 52a42 42 0 1 0 30 70a34 34 0 1 1 -30 -70z" fill="#E8E0D4"/><g fill="#E8E0D4"><circle cx="86" cy="80" r="4"/><circle cx="140" cy="46" r="3"/><circle cx="360" cy="60" r="3"/><circle cx="66" cy="170" r="2.5"/><circle cx="470" cy="190" r="3"/></g>'),
}
def base(): return '<rect x="128" y="418" width="256" height="40" rx="12" fill="url(#ivb)"/><rect x="152" y="390" width="208" height="34" rx="10" fill="url(#iv)"/>'
def band(x1,x2,y,h=34,sag=6):
  kx=x2-4
  return (f'<path d="M{kx+6} {y+4} C{kx+40} {y-4} {kx+70} {y+4} {kx+96} {y+20} L{kx+80} {y+26} L{kx+92} {y+40} C{kx+60} {y+26} {kx+34} {y+22} {kx+4} {y+22}Z" fill="url(#gt)"/>'
          f'<path d="M{kx} {y+16} C{kx+16} {y+44} {kx+30} {y+80} {kx+40} {y+112} L{kx+28} {y+106} L{kx+22} {y+122} C{kx+16} {y+90} {kx+4} {y+56} {kx-10} {y+28}Z" fill="url(#gt)"/>'
          f'<path d="M{x1} {y} Q{(x1+x2)/2} {y-sag} {x2} {y} L{x2} {y+h} Q{(x1+x2)/2} {y+h-sag} {x1} {y+h+2}Z" fill="url(#gd)"/>'
          f'<path d="M{x1+6} {y+5} Q{(x1+x2)/2} {y-sag+4} {x2-6} {y+5}" stroke="#FBE39A" stroke-width="4" fill="none" stroke-linecap="round" opacity=".7"/>'
          f'<ellipse cx="{kx}" cy="{y+h/2}" rx="15" ry="{h/2+2}" fill="#D9A42A" stroke="#B4801C" stroke-width="3"/>')
P={}
P['piyon']=base()+'<path d="M178 392 C190 330 214 290 226 262 L286 262 C298 290 322 330 334 392Z" fill="url(#iv)"/><rect x="200" y="244" width="112" height="26" rx="13" fill="url(#ivb)"/><circle cx="256" cy="186" r="70" fill="url(#iv)"/>'+band(182,330,166)
P['kale']=base()+'<path d="M180 392 L196 250 L316 250 L332 392Z" fill="url(#iv)"/><rect x="178" y="226" width="156" height="32" rx="8" fill="url(#ivb)"/><path d="M168 230 V130 H210 V162 H238 V130 H274 V162 H302 V130 H344 V230Z" fill="url(#iv)"/>'+band(168,344,182,36,0)
P['fil']=base()+'<path d="M182 392 C196 340 214 300 222 270 L290 270 C298 300 316 340 330 392Z" fill="url(#iv)"/><rect x="194" y="250" width="124" height="28" rx="14" fill="url(#ivb)"/><path d="M256 92 C312 132 330 186 316 228 C306 252 282 260 256 260 C230 260 206 252 196 228 C182 186 200 132 256 92Z" fill="url(#iv)"/><circle cx="256" cy="80" r="20" fill="url(#iv)"/><path d="M262 124 L296 172" stroke="#8A6A45" stroke-width="10" stroke-linecap="round"/>'+band(188,326,190,32,4)
P['vezir']=base()+'<path d="M176 392 C192 330 208 290 216 262 L296 262 C304 290 320 330 336 392Z" fill="url(#iv)"/><rect x="190" y="244" width="132" height="28" rx="14" fill="url(#ivb)"/><path d="M196 252 L170 128 L214 178 L234 106 L256 170 L278 106 L298 178 L342 128 L316 252Z" fill="url(#iv)"/><g fill="url(#iv)"><circle cx="170" cy="120" r="16"/><circle cx="234" cy="96" r="16"/><circle cx="278" cy="96" r="16"/><circle cx="342" cy="120" r="16"/></g>'+band(180,332,192,32,4)
P['sah']=base()+'<path d="M176 392 C192 330 208 290 216 262 L296 262 C304 290 320 330 336 392Z" fill="url(#iv)"/><rect x="186" y="244" width="140" height="28" rx="14" fill="url(#ivb)"/><path d="M194 252 C170 200 176 150 218 140 C236 136 248 146 256 160 C264 146 276 136 294 140 C336 150 342 200 318 252Z" fill="url(#iv)"/><path d="M256 60 V138 M226 90 H286" stroke="#EAD3AC" stroke-width="22" stroke-linecap="round"/>'+band(180,332,184,34,4)
P['at']=base()+'<path d="M196 392 C204 350 206 330 214 300 L298 300 C306 330 308 350 316 392Z" fill="url(#ivb)"/><path d="M176 64 L214 128 L298 128 L336 64 L346 150 C352 190 344 230 330 262 C320 288 318 312 316 330 C312 362 290 380 256 380 C222 380 200 362 196 330 C194 312 192 288 182 262 C168 230 160 190 166 150Z" fill="url(#iv)"/><path d="M190 96 L214 136 L196 150Z M322 96 L298 136 L316 150Z" fill="#8A5E3C" opacity=".75"/><path d="M256 112 C236 112 224 124 220 140 C236 146 248 162 256 182 C264 162 276 146 292 140 C288 124 276 112 256 112Z" fill="#5A3A24"/><path d="M256 236 V320" stroke="#F8EBD2" stroke-width="16" stroke-linecap="round"/><ellipse cx="236" cy="344" rx="9" ry="13" fill="#5A3A24"/><ellipse cx="276" cy="344" rx="9" ry="13" fill="#5A3A24"/>'+band(164,348,190,40,6)
for s,(bg,deco) in SLOTS.items():
  for p,body in P.items():
    if KART:  # yazı için alt kısmı boş, kararan varyant
      g='<g transform="translate(256 186) scale(.68) translate(-256 270)">'.replace('translate(-256 270)','translate(-256 -270)')
      fade='<linearGradient id="fd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0C1612" stop-opacity="0"/><stop offset=".55" stop-color="#0C1612" stop-opacity=".85"/><stop offset="1" stop-color="#0C1612"/></linearGradient>'
      svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">'+DEFS%(bg+fade)+f'<rect width="512" height="512" fill="url(#bg)"/>{deco}{g}{body}</g><rect y="300" width="512" height="212" fill="url(#fd)"/></svg>'
    else:
      svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">'+DEFS%bg+f'<rect width="512" height="512" fill="url(#bg)"/>{deco}<g transform="translate(256 270) scale(.86) translate(-256 -270)">{body}</g></svg>'
    open(f'{OUT}/{s}-{p}.svg','w').write(svg)
print('ok')
