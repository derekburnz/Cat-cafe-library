import sys, os, time
B = "/home/user/Cat-Cafe/assets/cat-cafe/blender"
sys.path.insert(0, B); os.chdir(B)
import bpy, common, palette, build_all, scenes
t0 = time.time()
common.reset_scene()
png = "/tmp/sk/" + palette.TEXTURE_NAME + ".png"; os.makedirs("/tmp/sk", exist_ok=True)
palette.write_palette_png(png)
mat = common.palette_material(png)
need = ["CatCafe_Furniture_Counter","CatCafe_Furniture_EspressoMachine_L2","CatCafe_Decor_MenuBoard","CatCafe_Decor_NeonSign",
"CatCafe_Furniture_WallShelf","CatCafe_Furniture_WindowSeat","CatCafe_Furniture_CatTree","CatCafe_Decor_FishTank","CatCafe_Decor_Rug",
"CatCafe_Furniture_TableRound","CatCafe_Furniture_Chair","CatCafe_Decor_Cup","CatCafe_Furniture_Cushion","CatCafe_Decor_PlantPot",
"CatCafe_Decor_WindowPlants","CatCafe_Decor_HangingLamp","CatCafe_Cat_Tabby","CatCafe_Cat_Tuxedo","CatCafe_Cat_Calico","CatCafe_Cat_Siamese",
"CatCafe_Cat_Void","CatCafe_Cat_Ginger","CatCafe_NPC_Customer_A","CatCafe_NPC_Customer_B","CatCafe_NPC_Customer_C"]
allA = build_all.all_assets(); built = {}
for n in need:
    if n in allA: built[n] = allA[n][0](mat)
    else: print("missing", n)
print("built", time.time()-t0)
sc = bpy.context.scene
sc.cycles.samples = 12
t1=time.time()
scenes.cafe(built, mat, "/tmp/sk", 12)
print("render", time.time()-t1)
