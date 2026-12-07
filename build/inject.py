# Embeds the logo (byte-for-byte) and the AAC soundtrack into the HTML template as base64.
import base64,sys
t=open('src/film.template.html').read()
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
t=t.replace('__LOGO__',b('assets/logo.png')).replace('__AUD__',b('out/audio.m4a'))
open('out/film_built.html','w').write(t);print('built',len(t),'bytes')
