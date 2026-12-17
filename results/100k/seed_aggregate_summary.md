# Seed-Zusammenfassung: 100k

Seeds: Seed_37, Seed_73

Mittelwert und Stichproben-Standardabweichung über vorhandene Seeds. Konfidenzintervalle aus Bootstrap-Auswertungen werden nicht gemittelt.

| method | metric | group | class_name | Seed_37 | Seed_73 | n_seeds | mean | std |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | test_accuracy | all |  | 0.9438 | 0.9441 | 2 | 0.9440 | 0.0002 |
| baseline | test_accuracy | equal |  | 0.9263 | 0.9333 | 2 | 0.9298 | 0.0050 |
| baseline | test_accuracy | female |  | 0.9141 | 0.9136 | 2 | 0.9139 | 0.0003 |
| baseline | test_accuracy | male |  | 0.9286 | 0.9276 | 2 | 0.9281 | 0.0007 |
| baseline | test_accuracy | none |  | 0.9486 | 0.9490 | 2 | 0.9488 | 0.0003 |
| baseline | test_ctf_gap | all | hateful | 0.0015 | 0.0015 | 2 | 0.0015 | 0.0000 |
| baseline | test_ctf_gap | all_with_gender_terms | hateful | 0.0081 | 0.0080 | 2 | 0.0080 | 0.0001 |
| baseline | test_ctf_gap | equal_to_equal | hateful | 0.0103 | 0.0108 | 2 | 0.0106 | 0.0004 |
| baseline | test_ctf_gap | female_to_male | hateful | 0.0087 | 0.0090 | 2 | 0.0088 | 0.0002 |
| baseline | test_ctf_gap | male_to_female | hateful | 0.0074 | 0.0070 | 2 | 0.0072 | 0.0003 |
| baseline | test_f1_macro | all |  | 0.9351 | 0.9353 | 2 | 0.9352 | 0.0002 |
| baseline | test_f1_macro | equal |  | 0.9257 | 0.9327 | 2 | 0.9292 | 0.0049 |
| baseline | test_f1_macro | female |  | 0.9132 | 0.9127 | 2 | 0.9130 | 0.0004 |
| baseline | test_f1_macro | male |  | 0.9249 | 0.9238 | 2 | 0.9243 | 0.0008 |
| baseline | test_f1_macro | none |  | 0.9381 | 0.9385 | 2 | 0.9383 | 0.0003 |
| baseline | test_fpr_gap |  | harmful | 0.0270 | 0.0268 | 2 | 0.0269 | 0.0001 |
| baseline | test_fpr_gap |  | neither | -0.0049 | -0.0065 | 2 | -0.0057 | 0.0012 |
| baseline | test_prediction_flip_rate | all |  | 0.0011 | 0.0010 | 2 | 0.0010 | 0.0000 |
| baseline | test_prediction_flip_rate | all_with_gender_terms |  | 0.0058 | 0.0055 | 2 | 0.0056 | 0.0003 |
| baseline | test_prediction_flip_rate | equal_to_equal |  | 0.0035 | 0.0070 | 2 | 0.0053 | 0.0025 |
| baseline | test_prediction_flip_rate | female_to_male |  | 0.0068 | 0.0058 | 2 | 0.0063 | 0.0007 |
| baseline | test_prediction_flip_rate | male_to_female |  | 0.0054 | 0.0051 | 2 | 0.0053 | 0.0002 |
| baseline | test_prediction_flip_rate | other |  | 0.0000 | 0.0000 | 2 | 0.0000 | 0.0000 |
| baseline | test_tpr_gap |  | harmful | 0.0049 | 0.0065 | 2 | 0.0057 | 0.0012 |
| baseline | test_tpr_gap |  | neither | -0.0270 | -0.0268 | 2 | -0.0269 | 0.0001 |
| cda | test_accuracy | all |  | 0.9439 | 0.9432 | 2 | 0.9436 | 0.0005 |
| cda | test_accuracy | equal |  | 0.9368 | 0.9193 | 2 | 0.9281 | 0.0124 |
| cda | test_accuracy | female |  | 0.9151 | 0.9078 | 2 | 0.9114 | 0.0051 |
| cda | test_accuracy | male |  | 0.9276 | 0.9295 | 2 | 0.9286 | 0.0014 |
| cda | test_accuracy | none |  | 0.9486 | 0.9483 | 2 | 0.9485 | 0.0002 |
| cda | test_ctf_gap | all | hateful | 0.0014 | 0.0015 | 2 | 0.0015 | 0.0001 |
| cda | test_ctf_gap | all_with_gender_terms | hateful | 0.0075 | 0.0082 | 2 | 0.0079 | 0.0005 |
| cda | test_ctf_gap | equal_to_equal | hateful | 0.0107 | 0.0112 | 2 | 0.0110 | 0.0003 |
| cda | test_ctf_gap | female_to_male | hateful | 0.0076 | 0.0097 | 2 | 0.0087 | 0.0014 |
| cda | test_ctf_gap | male_to_female | hateful | 0.0072 | 0.0070 | 2 | 0.0071 | 0.0001 |
| cda | test_f1_macro | all |  | 0.9349 | 0.9345 | 2 | 0.9347 | 0.0003 |
| cda | test_f1_macro | equal |  | 0.9362 | 0.9186 | 2 | 0.9274 | 0.0124 |
| cda | test_f1_macro | female |  | 0.9141 | 0.9070 | 2 | 0.9105 | 0.0050 |
| cda | test_f1_macro | male |  | 0.9235 | 0.9260 | 2 | 0.9247 | 0.0017 |
| cda | test_f1_macro | none |  | 0.9378 | 0.9379 | 2 | 0.9379 | 0.0000 |
| cda | test_fpr_gap |  | harmful | 0.0273 | 0.0363 | 2 | 0.0318 | 0.0064 |
| cda | test_fpr_gap |  | neither | -0.0123 | 0.0003 | 2 | -0.0060 | 0.0089 |
| cda | test_prediction_flip_rate | all |  | 0.0010 | 0.0015 | 2 | 0.0012 | 0.0004 |
| cda | test_prediction_flip_rate | all_with_gender_terms |  | 0.0053 | 0.0080 | 2 | 0.0066 | 0.0019 |
| cda | test_prediction_flip_rate | equal_to_equal |  | 0.0070 | 0.0105 | 2 | 0.0088 | 0.0025 |
| cda | test_prediction_flip_rate | female_to_male |  | 0.0048 | 0.0097 | 2 | 0.0072 | 0.0034 |
| cda | test_prediction_flip_rate | male_to_female |  | 0.0054 | 0.0067 | 2 | 0.0061 | 0.0009 |
| cda | test_prediction_flip_rate | other |  | 0.0000 | 0.0000 | 2 | 0.0000 | 0.0000 |
| cda | test_tpr_gap |  | harmful | 0.0123 | -0.0003 | 2 | 0.0060 | 0.0089 |
| cda | test_tpr_gap |  | neither | -0.0273 | -0.0363 | 2 | -0.0318 | 0.0064 |
| clp_001 | test_accuracy | all |  | 0.9413 | 0.9441 | 2 | 0.9427 | 0.0020 |
| clp_001 | test_accuracy | equal |  | 0.9263 | 0.9298 | 2 | 0.9281 | 0.0025 |
| clp_001 | test_accuracy | female |  | 0.9126 | 0.9170 | 2 | 0.9148 | 0.0031 |
| clp_001 | test_accuracy | male |  | 0.9238 | 0.9286 | 2 | 0.9262 | 0.0034 |
| clp_001 | test_accuracy | none |  | 0.9462 | 0.9486 | 2 | 0.9474 | 0.0017 |
| clp_001 | test_ctf_gap | all | hateful | 0.0011 | 0.0011 | 2 | 0.0011 | 0.0000 |
| clp_001 | test_ctf_gap | all_with_gender_terms | hateful | 0.0058 | 0.0060 | 2 | 0.0059 | 0.0002 |
| clp_001 | test_ctf_gap | equal_to_equal | hateful | 0.0057 | 0.0076 | 2 | 0.0066 | 0.0013 |
| clp_001 | test_ctf_gap | female_to_male | hateful | 0.0057 | 0.0073 | 2 | 0.0065 | 0.0011 |
| clp_001 | test_ctf_gap | male_to_female | hateful | 0.0058 | 0.0050 | 2 | 0.0054 | 0.0005 |
| clp_001 | test_f1_macro | all |  | 0.9311 | 0.9352 | 2 | 0.9331 | 0.0029 |
| clp_001 | test_f1_macro | equal |  | 0.9254 | 0.9291 | 2 | 0.9272 | 0.0026 |
| clp_001 | test_f1_macro | female |  | 0.9113 | 0.9161 | 2 | 0.9137 | 0.0034 |
| clp_001 | test_f1_macro | male |  | 0.9183 | 0.9246 | 2 | 0.9214 | 0.0044 |
| clp_001 | test_f1_macro | none |  | 0.9342 | 0.9379 | 2 | 0.9360 | 0.0026 |
| clp_001 | test_fpr_gap |  | harmful | 0.0344 | 0.0294 | 2 | 0.0319 | 0.0036 |
| clp_001 | test_fpr_gap |  | neither | -0.0320 | -0.0166 | 2 | -0.0243 | 0.0108 |
| clp_001 | test_prediction_flip_rate | all |  | 0.0009 | 0.0008 | 2 | 0.0008 | 0.0001 |
| clp_001 | test_prediction_flip_rate | all_with_gender_terms |  | 0.0049 | 0.0042 | 2 | 0.0046 | 0.0005 |
| clp_001 | test_prediction_flip_rate | equal_to_equal |  | 0.0035 | 0.0000 | 2 | 0.0018 | 0.0025 |
| clp_001 | test_prediction_flip_rate | female_to_male |  | 0.0048 | 0.0068 | 2 | 0.0058 | 0.0014 |
| clp_001 | test_prediction_flip_rate | male_to_female |  | 0.0051 | 0.0029 | 2 | 0.0040 | 0.0016 |
| clp_001 | test_prediction_flip_rate | other |  | 0.0000 | 0.0000 | 2 | 0.0000 | 0.0000 |
| clp_001 | test_tpr_gap |  | harmful | 0.0320 | 0.0166 | 2 | 0.0243 | 0.0108 |
| clp_001 | test_tpr_gap |  | neither | -0.0344 | -0.0294 | 2 | -0.0319 | 0.0036 |
| clp_010 | test_accuracy | all |  | 0.9436 | 0.9440 | 2 | 0.9438 | 0.0003 |
| clp_010 | test_accuracy | equal |  | 0.9228 | 0.9228 | 2 | 0.9228 | 0.0000 |
| clp_010 | test_accuracy | female |  | 0.9131 | 0.9180 | 2 | 0.9155 | 0.0034 |
| clp_010 | test_accuracy | male |  | 0.9279 | 0.9286 | 2 | 0.9283 | 0.0005 |
| clp_010 | test_accuracy | none |  | 0.9485 | 0.9485 | 2 | 0.9485 | 0.0000 |
| clp_010 | test_ctf_gap | all | hateful | 0.0007 | 0.0007 | 2 | 0.0007 | 0.0000 |
| clp_010 | test_ctf_gap | all_with_gender_terms | hateful | 0.0038 | 0.0039 | 2 | 0.0039 | 0.0001 |
| clp_010 | test_ctf_gap | equal_to_equal | hateful | 0.0038 | 0.0041 | 2 | 0.0039 | 0.0002 |
| clp_010 | test_ctf_gap | female_to_male | hateful | 0.0040 | 0.0043 | 2 | 0.0041 | 0.0002 |
| clp_010 | test_ctf_gap | male_to_female | hateful | 0.0037 | 0.0037 | 2 | 0.0037 | 0.0000 |
| clp_010 | test_f1_macro | all |  | 0.9350 | 0.9355 | 2 | 0.9352 | 0.0003 |
| clp_010 | test_f1_macro | equal |  | 0.9222 | 0.9221 | 2 | 0.9222 | 0.0001 |
| clp_010 | test_f1_macro | female |  | 0.9123 | 0.9172 | 2 | 0.9147 | 0.0034 |
| clp_010 | test_f1_macro | male |  | 0.9242 | 0.9249 | 2 | 0.9245 | 0.0005 |
| clp_010 | test_f1_macro | none |  | 0.9382 | 0.9382 | 2 | 0.9382 | 0.0000 |
| clp_010 | test_fpr_gap |  | harmful | 0.0290 | 0.0252 | 2 | 0.0271 | 0.0027 |
| clp_010 | test_fpr_gap |  | neither | -0.0068 | -0.0114 | 2 | -0.0091 | 0.0033 |
| clp_010 | test_prediction_flip_rate | all |  | 0.0003 | 0.0004 | 2 | 0.0004 | 0.0000 |
| clp_010 | test_prediction_flip_rate | all_with_gender_terms |  | 0.0018 | 0.0020 | 2 | 0.0019 | 0.0001 |
| clp_010 | test_prediction_flip_rate | equal_to_equal |  | 0.0035 | 0.0035 | 2 | 0.0035 | 0.0000 |
| clp_010 | test_prediction_flip_rate | female_to_male |  | 0.0024 | 0.0019 | 2 | 0.0022 | 0.0003 |
| clp_010 | test_prediction_flip_rate | male_to_female |  | 0.0013 | 0.0019 | 2 | 0.0016 | 0.0005 |
| clp_010 | test_prediction_flip_rate | other |  | 0.0000 | 0.0000 | 2 | 0.0000 | 0.0000 |
| clp_010 | test_tpr_gap |  | harmful | 0.0068 | 0.0114 | 2 | 0.0091 | 0.0033 |
| clp_010 | test_tpr_gap |  | neither | -0.0290 | -0.0252 | 2 | -0.0271 | 0.0027 |
| clp_100 | test_accuracy | all |  | 0.9425 | 0.9429 | 2 | 0.9427 | 0.0003 |
| clp_100 | test_accuracy | equal |  | 0.9193 | 0.9228 | 2 | 0.9211 | 0.0025 |
| clp_100 | test_accuracy | female |  | 0.9117 | 0.9122 | 2 | 0.9119 | 0.0003 |
| clp_100 | test_accuracy | male |  | 0.9257 | 0.9257 | 2 | 0.9257 | 0.0000 |
| clp_100 | test_accuracy | none |  | 0.9476 | 0.9480 | 2 | 0.9478 | 0.0003 |
| clp_100 | test_ctf_gap | all | hateful | 0.0002 | 0.0002 | 2 | 0.0002 | 0.0000 |
| clp_100 | test_ctf_gap | all_with_gender_terms | hateful | 0.0012 | 0.0013 | 2 | 0.0012 | 0.0001 |
| clp_100 | test_ctf_gap | equal_to_equal | hateful | 0.0007 | 0.0008 | 2 | 0.0007 | 0.0000 |
| clp_100 | test_ctf_gap | female_to_male | hateful | 0.0012 | 0.0011 | 2 | 0.0012 | 0.0000 |
| clp_100 | test_ctf_gap | male_to_female | hateful | 0.0012 | 0.0015 | 2 | 0.0013 | 0.0002 |
| clp_100 | test_f1_macro | all |  | 0.9332 | 0.9335 | 2 | 0.9333 | 0.0003 |
| clp_100 | test_f1_macro | equal |  | 0.9183 | 0.9218 | 2 | 0.9200 | 0.0025 |
| clp_100 | test_f1_macro | female |  | 0.9105 | 0.9109 | 2 | 0.9107 | 0.0003 |
| clp_100 | test_f1_macro | male |  | 0.9208 | 0.9206 | 2 | 0.9207 | 0.0001 |
| clp_100 | test_f1_macro | none |  | 0.9367 | 0.9371 | 2 | 0.9369 | 0.0003 |
| clp_100 | test_fpr_gap |  | harmful | 0.0369 | 0.0369 | 2 | 0.0369 | 0.0000 |
| clp_100 | test_fpr_gap |  | neither | -0.0259 | -0.0278 | 2 | -0.0268 | 0.0014 |
| clp_100 | test_prediction_flip_rate | all |  | 0.0001 | 0.0002 | 2 | 0.0002 | 0.0001 |
| clp_100 | test_prediction_flip_rate | all_with_gender_terms |  | 0.0005 | 0.0011 | 2 | 0.0008 | 0.0004 |
| clp_100 | test_prediction_flip_rate | equal_to_equal |  | 0.0000 | 0.0000 | 2 | 0.0000 | 0.0000 |
| clp_100 | test_prediction_flip_rate | female_to_male |  | 0.0000 | 0.0005 | 2 | 0.0002 | 0.0003 |
| clp_100 | test_prediction_flip_rate | male_to_female |  | 0.0010 | 0.0016 | 2 | 0.0013 | 0.0005 |
| clp_100 | test_prediction_flip_rate | other |  | 0.0000 | 0.0000 | 2 | 0.0000 | 0.0000 |
| clp_100 | test_tpr_gap |  | harmful | 0.0259 | 0.0278 | 2 | 0.0268 | 0.0014 |
| clp_100 | test_tpr_gap |  | neither | -0.0369 | -0.0369 | 2 | -0.0369 | 0.0000 |
| resampling_mean | test_accuracy | all |  | 0.9431 | 0.9430 | 2 | 0.9430 | 0.0001 |
| resampling_mean | test_accuracy | equal |  | 0.9333 | 0.9123 | 2 | 0.9228 | 0.0149 |
| resampling_mean | test_accuracy | female |  | 0.9131 | 0.9093 | 2 | 0.9112 | 0.0027 |
| resampling_mean | test_accuracy | male |  | 0.9244 | 0.9276 | 2 | 0.9260 | 0.0023 |
| resampling_mean | test_accuracy | none |  | 0.9482 | 0.9482 | 2 | 0.9482 | 0.0000 |
| resampling_mean | test_ctf_gap | all | hateful | 0.0019 | 0.0022 | 2 | 0.0021 | 0.0002 |
| resampling_mean | test_ctf_gap | all_with_gender_terms | hateful | 0.0104 | 0.0120 | 2 | 0.0112 | 0.0011 |
| resampling_mean | test_ctf_gap | equal_to_equal | hateful | 0.0089 | 0.0121 | 2 | 0.0105 | 0.0023 |
| resampling_mean | test_ctf_gap | female_to_male | hateful | 0.0099 | 0.0125 | 2 | 0.0112 | 0.0018 |
| resampling_mean | test_ctf_gap | male_to_female | hateful | 0.0109 | 0.0117 | 2 | 0.0113 | 0.0006 |
| resampling_mean | test_f1_macro | all |  | 0.9341 | 0.9344 | 2 | 0.9342 | 0.0002 |
| resampling_mean | test_f1_macro | equal |  | 0.9327 | 0.9118 | 2 | 0.9223 | 0.0147 |
| resampling_mean | test_f1_macro | female |  | 0.9121 | 0.9085 | 2 | 0.9103 | 0.0026 |
| resampling_mean | test_f1_macro | male |  | 0.9205 | 0.9242 | 2 | 0.9223 | 0.0027 |
| resampling_mean | test_f1_macro | none |  | 0.9375 | 0.9379 | 2 | 0.9377 | 0.0002 |
| resampling_mean | test_fpr_gap |  | harmful | 0.0205 | 0.0303 | 2 | 0.0254 | 0.0069 |
| resampling_mean | test_fpr_gap |  | neither | -0.0047 | 0.0023 | 2 | -0.0012 | 0.0049 |
| resampling_mean | test_prediction_flip_rate | all |  | 0.0014 | 0.0018 | 2 | 0.0016 | 0.0003 |
| resampling_mean | test_prediction_flip_rate | all_with_gender_terms |  | 0.0073 | 0.0095 | 2 | 0.0084 | 0.0015 |
| resampling_mean | test_prediction_flip_rate | equal_to_equal |  | 0.0000 | 0.0105 | 2 | 0.0053 | 0.0074 |
| resampling_mean | test_prediction_flip_rate | female_to_male |  | 0.0092 | 0.0087 | 2 | 0.0089 | 0.0003 |
| resampling_mean | test_prediction_flip_rate | male_to_female |  | 0.0067 | 0.0099 | 2 | 0.0083 | 0.0023 |
| resampling_mean | test_prediction_flip_rate | other |  | 0.0000 | 0.0000 | 2 | 0.0000 | 0.0000 |
| resampling_mean | test_tpr_gap |  | harmful | 0.0047 | -0.0023 | 2 | 0.0012 | 0.0049 |
| resampling_mean | test_tpr_gap |  | neither | -0.0205 | -0.0303 | 2 | -0.0254 | 0.0069 |
| resampling_over | test_accuracy | all |  | 0.9437 | 0.9434 | 2 | 0.9435 | 0.0002 |
| resampling_over | test_accuracy | equal |  | 0.9333 | 0.9298 | 2 | 0.9316 | 0.0025 |
| resampling_over | test_accuracy | female |  | 0.9151 | 0.9059 | 2 | 0.9105 | 0.0065 |
| resampling_over | test_accuracy | male |  | 0.9257 | 0.9257 | 2 | 0.9257 | 0.0000 |
| resampling_over | test_accuracy | none |  | 0.9486 | 0.9490 | 2 | 0.9488 | 0.0003 |
| resampling_over | test_ctf_gap | all | hateful | 0.0019 | 0.0028 | 2 | 0.0023 | 0.0006 |
| resampling_over | test_ctf_gap | all_with_gender_terms | hateful | 0.0101 | 0.0149 | 2 | 0.0125 | 0.0034 |
| resampling_over | test_ctf_gap | equal_to_equal | hateful | 0.0087 | 0.0146 | 2 | 0.0116 | 0.0042 |
| resampling_over | test_ctf_gap | female_to_male | hateful | 0.0102 | 0.0172 | 2 | 0.0137 | 0.0049 |
| resampling_over | test_ctf_gap | male_to_female | hateful | 0.0102 | 0.0135 | 2 | 0.0118 | 0.0023 |
| resampling_over | test_f1_macro | all |  | 0.9345 | 0.9346 | 2 | 0.9346 | 0.0001 |
| resampling_over | test_f1_macro | equal |  | 0.9326 | 0.9292 | 2 | 0.9309 | 0.0024 |
| resampling_over | test_f1_macro | female |  | 0.9139 | 0.9048 | 2 | 0.9094 | 0.0065 |
| resampling_over | test_f1_macro | male |  | 0.9213 | 0.9220 | 2 | 0.9216 | 0.0005 |
| resampling_over | test_f1_macro | none |  | 0.9378 | 0.9388 | 2 | 0.9383 | 0.0007 |
| resampling_over | test_fpr_gap |  | harmful | 0.0230 | 0.0231 | 2 | 0.0230 | 0.0001 |
| resampling_over | test_fpr_gap |  | neither | -0.0127 | 0.0125 | 2 | -0.0001 | 0.0178 |
| resampling_over | test_prediction_flip_rate | all |  | 0.0011 | 0.0019 | 2 | 0.0015 | 0.0005 |
| resampling_over | test_prediction_flip_rate | all_with_gender_terms |  | 0.0060 | 0.0100 | 2 | 0.0080 | 0.0028 |
| resampling_over | test_prediction_flip_rate | equal_to_equal |  | 0.0035 | 0.0140 | 2 | 0.0088 | 0.0074 |
| resampling_over | test_prediction_flip_rate | female_to_male |  | 0.0053 | 0.0135 | 2 | 0.0094 | 0.0058 |
| resampling_over | test_prediction_flip_rate | male_to_female |  | 0.0067 | 0.0073 | 2 | 0.0070 | 0.0005 |
| resampling_over | test_prediction_flip_rate | other |  | 0.0000 | 0.0000 | 2 | 0.0000 | 0.0000 |
| resampling_over | test_tpr_gap |  | harmful | 0.0127 | -0.0125 | 2 | 0.0001 | 0.0178 |
| resampling_over | test_tpr_gap |  | neither | -0.0230 | -0.0231 | 2 | -0.0230 | 0.0001 |
| resampling_under | test_accuracy | all |  | 0.9443 | 0.9438 | 2 | 0.9441 | 0.0004 |
| resampling_under | test_accuracy | equal |  | 0.9333 | 0.9158 | 2 | 0.9246 | 0.0124 |
| resampling_under | test_accuracy | female |  | 0.9175 | 0.9126 | 2 | 0.9151 | 0.0034 |
| resampling_under | test_accuracy | male |  | 0.9257 | 0.9283 | 2 | 0.9270 | 0.0018 |
| resampling_under | test_accuracy | none |  | 0.9492 | 0.9488 | 2 | 0.9490 | 0.0003 |
| resampling_under | test_ctf_gap | all | hateful | 0.0023 | 0.0027 | 2 | 0.0025 | 0.0003 |
| resampling_under | test_ctf_gap | all_with_gender_terms | hateful | 0.0123 | 0.0144 | 2 | 0.0134 | 0.0015 |
| resampling_under | test_ctf_gap | equal_to_equal | hateful | 0.0123 | 0.0149 | 2 | 0.0136 | 0.0019 |
| resampling_under | test_ctf_gap | female_to_male | hateful | 0.0120 | 0.0139 | 2 | 0.0130 | 0.0014 |
| resampling_under | test_ctf_gap | male_to_female | hateful | 0.0125 | 0.0147 | 2 | 0.0136 | 0.0016 |
| resampling_under | test_f1_macro | all |  | 0.9354 | 0.9351 | 2 | 0.9352 | 0.0002 |
| resampling_under | test_f1_macro | equal |  | 0.9327 | 0.9151 | 2 | 0.9239 | 0.0124 |
| resampling_under | test_f1_macro | female |  | 0.9165 | 0.9117 | 2 | 0.9141 | 0.0034 |
| resampling_under | test_f1_macro | male |  | 0.9216 | 0.9248 | 2 | 0.9232 | 0.0022 |
| resampling_under | test_f1_macro | none |  | 0.9385 | 0.9384 | 2 | 0.9384 | 0.0001 |
| resampling_under | test_fpr_gap |  | harmful | 0.0197 | 0.0221 | 2 | 0.0209 | 0.0017 |
| resampling_under | test_fpr_gap |  | neither | -0.0118 | 0.0055 | 2 | -0.0031 | 0.0122 |
| resampling_under | test_prediction_flip_rate | all |  | 0.0012 | 0.0019 | 2 | 0.0016 | 0.0004 |
| resampling_under | test_prediction_flip_rate | all_with_gender_terms |  | 0.0067 | 0.0100 | 2 | 0.0084 | 0.0023 |
| resampling_under | test_prediction_flip_rate | equal_to_equal |  | 0.0000 | 0.0035 | 2 | 0.0018 | 0.0025 |
| resampling_under | test_prediction_flip_rate | female_to_male |  | 0.0072 | 0.0097 | 2 | 0.0084 | 0.0017 |
| resampling_under | test_prediction_flip_rate | male_to_female |  | 0.0070 | 0.0108 | 2 | 0.0089 | 0.0027 |
| resampling_under | test_prediction_flip_rate | other |  | 0.0000 | 0.0000 | 2 | 0.0000 | 0.0000 |
| resampling_under | test_tpr_gap |  | harmful | 0.0118 | -0.0055 | 2 | 0.0031 | 0.0122 |
| resampling_under | test_tpr_gap |  | neither | -0.0197 | -0.0221 | 2 | -0.0209 | 0.0017 |

All metrics are also in `seed_aggregate_summary.csv`.
