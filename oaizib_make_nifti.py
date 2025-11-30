# get oai-zib (and imorphics) images and bone annotations
# run totalsegmentator on femur and tibia
# compute dice
from fetch.oai import ZDS, OAI_ROOT
from fetch.load import targz2nii
from fetch.load import load_image
import numpy as np
from fetch.util import dice_fn
import pandas as pd

def fwd_tx_mask(x):
    x = np.moveaxis(x, -1 ,0)
    x = np.rot90(x, k=2)
    return x

ds = ZDS()
# targzs = (OAI_ROOT + '/' + ds.df['IMAGE_PATH']).to_list()
# for i, targz in enumerate(targzs):
#     niigz = targz.replace('.tar.','.nii.')
#     targz2nii(targz, niigz)
#     print(f"{i:4d}/{len(targzs)}: {niigz}")

outrows = []
for i, row in ds.df.iterrows():
    niigz = OAI_ROOT + '/' + row['IMAGE_PATH'].replace('.tar.','.nii.')
    predroot = f'{niigz}_totalsegmentator'
    if not os.path.exists(predroot): continue
    pred_femur_left_path = f'{predroot}/femur_left.nii.gz'
    pred_femur_right_path = f'{predroot}/femur_right.nii.gz'
    pred_tibia_path = f'{predroot}/tibia.nii.gz'
    pred_femur_left = load_image(pred_femur_left_path)
    pred_femur_right = load_image(pred_femur_right_path)
    pred_tibia = load_image(pred_tibia_path)

    annotation = OAI_ROOT + row['mask'].replace('oai/OAI-ZIB/', 'OAI-ZIB/')
    annotation = load_image(annotation)
    femur = fwd_tx_mask(annotation == 1)
    tibia = fwd_tx_mask(annotation == 3)
    dice_femur = max(dice_fn(femur, pred_femur_left), dice_fn(femur, pred_femur_right))
    dice_tibia = dice_fn(tibia, pred_tibia)
    outrow = dict(idstr=row['idstr'],dice_femur=dice_femur,dice_tibia=dice_tibia,)
    outrows.append(outrow)
outdf = pd.DataFrame(outrows)
outdf.to_csv('/home/asy51/code/TotalSegmentator/oaizib_dice.csv', index=False)