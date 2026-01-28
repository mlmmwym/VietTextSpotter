coco_path=$1
CUDA_VISIBLE_DEVICES=2 python main.py  -c config/ESTS/ESTS_5scale_vintext_finetune.py --coco_path $coco_path --output_dir logs/ESTS/epoch_60\
        --train_dataset vintext \
        --val_dataset vintext_val \
        --options dn_scalar=100 embed_init_tgt=TRUE \
	dn_label_coef=1.0 dn_bbox_coef=1.0 use_ema=False \
	dn_box_noise_scale=1.0
