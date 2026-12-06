import json
s=open('src.html').read().replace('__DATA__',open('work/songs.json').read())
open('index.html','w').write(s)
