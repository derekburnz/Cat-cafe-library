import sys
sys.argv=[sys.argv[0],'none']
src=open('render_store.py').read()
exec(src.split('def shot_peek')[0])
for n in ['Cat_Tabby_Sit','Square_Cannon','Plot_LuckyCat_4','Menu_Tray','Menu_RainbowCake','Furniture_EspressoMachine_L3']:
    full='CatCafe_'+n
    if full not in ASSETS:
        print('MISSING',n); continue
    objs=place(n,(0,0,0)); lo,hi=wbounds(objs)
    print(n,[round(v,2) for v in lo],[round(v,2) for v in hi], len(objs))
    if n=='Cat_Tabby_Sit':
        print(sorted(o.name for o in objs))
    clear()
print([k for k in ASSETS if 'Barista' in k or 'Waiter' in k or 'Apron' in k or 'Customer' in k][:30])
