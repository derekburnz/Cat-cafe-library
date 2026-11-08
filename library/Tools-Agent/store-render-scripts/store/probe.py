import sys
sys.argv=[sys.argv[0],'none']
exec(open('render_store.py').read().split('# ---- shots')[0])
for n in ['Cat_Ginger_Sit','Cat_Ginger','Cat_Tabby_Gold_Sit','Alley_Crate','Item_Net_L2','Furniture_Counter','Furniture_WindowSeat','Furniture_CatTree','Furniture_Cushion','Furniture_TableRound','Alley_Dumpster','Prop_FishCoin']:
    objs=place(n,(0,0,0)); lo,hi=wbounds(objs)
    extra=''
    if n.startswith('Cat'):
        hl,hh=wbounds(objs,'_Head'); el,eh=wbounds(objs,'_Eye1'); extra=f' head {[round(v,2) for v in hl]} {[round(v,2) for v in hh]} eye z {round(el.z,2)}-{round(eh.z,2)} y {round(el.y,2)}'
    print(n,[round(v,2) for v in lo],[round(v,2) for v in hi],extra)
    clear()
