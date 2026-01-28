coco_path=$1
CUDA_VISIBLE_DEVICES=0 python  main.py  -c config/ESTS/ESTS_5scale_vintext_finetune.py --coco_path $coco_path --output_dir logs/ESTS/trq_test_vintext\
        --train_dataset vintext:vintext_val \
        --val_dataset vintext_test \
        --pretrain_model_path pretrain.pth \
        --finetune_ignore transformer.decoder.rec_cls transformer.decoder.rec_proj transformer.rec_cls transformer.rec_proj \
        --options dn_scalar=100 embed_init_tgt=TRUE \
		dn_label_coef=1.0 dn_bbox_coef=1.0 use_ema=False \
		dn_box_noise_scale=1.0