import re,sys
p=sys.argv[1]; s=open(p,encoding='utf-8',newline='').read()
if 'class="legalnote"' in s: print('legal note already there'); sys.exit()
NOTE='''
  <!-- LEGAL NOTE: approved by Dr. Strong Dec 29 2026; keep on every rebuild -->
  <style>.legalnote{padding:10px max(16px,3vw);border-top:1px solid var(--line);background:var(--panel);color:var(--ink2);font-size:13px;line-height:1.5}.legalnote a{color:var(--brand);white-space:nowrap}.legalnote .es,html[lang="es"] .legalnote .en{display:none}html[lang="es"] .legalnote .es{display:inline}@media (min-width:901px){html:not(.embed) .app{grid-template-rows:auto minmax(0,1fr) auto}}</style>
  <footer class="legalnote"><span class="en">For general information only, not legal advice. Summaries may contain errors; the linked official decision controls. See a mistake? Email</span><span class="es" lang="es">Solo para información general; no es asesoría legal. Los resúmenes pueden contener errores; prevalece la decisión oficial enlazada. ¿Ve un error? Escriba a</span> <a href="mailto:admin@cdacompany.com?subject=Due%20Process%20Map%20correction">admin@cdacompany.com</a></footer>'''
s,n=re.subn(r'(<aside class="col side" id="side"[^>]*></aside>\s*</div>)',lambda m:m.group(1)+NOTE,s)
if n!=1: sys.exit('LEGAL NOTE FAILED: anchor found %d times'%n)
open(p,'w',encoding='utf-8',newline='').write(s); print('legal note added')
