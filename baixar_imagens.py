# Baixa as imagens do atlas (Wikimedia Commons) no seu computador.
# Uso: python3 baixar_imagens.py  -> cria a pasta "imagens_atlas". Depois compacte em .zip e envie no chat.
import os, time, urllib.request, urllib.error
URLS = {
 "scabies": "https://upload.wikimedia.org/wikipedia/commons/1/10/Scabies-burrow.jpg",
 "tinea": "https://upload.wikimedia.org/wikipedia/commons/3/3a/Ringworm_on_the_arm%2C_or_tinea_corporis_due_to_Trichophyton_mentagrophytes_PHIL_2938_lores.jpg",
 "impetigo": "https://upload.wikimedia.org/wikipedia/commons/f/f0/Impetigo_elbow.jpg",
 "capitis": "https://upload.wikimedia.org/wikipedia/commons/3/30/Disease_known_as_ringworm%2C_or_tinea_capitis.jpg",
 "malar": "https://upload.wikimedia.org/wikipedia/commons/5/52/Lupusfoto.jpg",
 "hives": "https://upload.wikimedia.org/wikipedia/commons/6/64/Hives_urticaria.jpg",
 "angioedema": "https://upload.wikimedia.org/wikipedia/commons/7/78/AngioedemaFra.JPG",
 "dengue": "https://upload.wikimedia.org/wikipedia/commons/a/ad/Dengue_recovery_rash_%28White_islands_in_red_sea%29.jpg",
 "syphpalm": "https://upload.wikimedia.org/wikipedia/commons/b/b5/Congenital_syphilis_rash_on_palm.jpg",
 "hutch": "https://upload.wikimedia.org/wikipedia/commons/5/55/Congenital_syphilis_Hutchinson_teeth.jpg",
 "epidural": "https://upload.wikimedia.org/wikipedia/commons/f/f9/EpiduralHematoma.jpg",
 "subdural": "https://upload.wikimedia.org/wikipedia/commons/3/38/Trauma_subdural_arrow.jpg",
 "ich": "https://upload.wikimedia.org/wikipedia/commons/1/1c/Intracerebral_hemorrage_%28CT_scan%29.jpg",
 "pneumoperit": "https://upload.wikimedia.org/wikipedia/commons/e/eb/Chest_X-ray_showing_presence_of_free_air_under_left_diaphragm.png",
 "sbo": "https://upload.wikimedia.org/wikipedia/commons/d/dc/Upright_X-ray_demonstrating_small_bowel_obstruction.jpg",
 "volvulus": "https://upload.wikimedia.org/wikipedia/commons/9/94/Sigmoidvolvulus.jpg",
 "stemi": "https://upload.wikimedia.org/wikipedia/commons/7/76/12_Lead_EKG_ST_Elevation_tracing_color_coded.jpg",
 "afib": "https://upload.wikimedia.org/wikipedia/commons/f/f7/Atrial_Fibrillation_in_two_leads.jpg",
 "bavt": "https://upload.wikimedia.org/wikipedia/commons/1/16/3rd_degree_heart_block.PNG",
 "hyperk": "https://upload.wikimedia.org/wikipedia/commons/6/67/Hyperkalemia_ECG.jpg",
 "pericecg": "https://upload.wikimedia.org/wikipedia/commons/8/85/PericarditisECG.JPG",
 "chf": "https://upload.wikimedia.org/wikipedia/commons/5/5f/Chest_radiograph_with_signs_of_congestive_heart_failure_-_annotated.jpg",
 "ptx": "https://upload.wikimedia.org/wikipedia/commons/5/5a/X-ray_of_pneumothorax_signs.jpg",
 "tb": "https://upload.wikimedia.org/wikipedia/commons/9/9c/Tuberculosis-x-ray-1.jpg",
 "croup": "https://upload.wikimedia.org/wikipedia/commons/1/12/Croup_steeple_sign.jpg",
 "epiglott": "https://upload.wikimedia.org/wikipedia/commons/5/5c/Epiglottitis.jpg",
 "strep": "https://upload.wikimedia.org/wikipedia/commons/4/4f/Strep_throat2010.JPG",
 "greyturner": "https://upload.wikimedia.org/wikipedia/commons/5/5d/Hemorrhagic_pancreatitis_-_Grey_Turner%27s_sign.jpg",
 "caput": "https://upload.wikimedia.org/wikipedia/commons/8/86/Caput_medusae.jpg",
 "jaundice": "https://upload.wikimedia.org/wikipedia/commons/7/7c/Jaundice_in_newborn.jpg",
 "tourniquet": "https://upload.wikimedia.org/wikipedia/commons/8/83/Positive-tourniquet-test.gif",
 "lepto": "https://upload.wikimedia.org/wikipedia/commons/5/5c/Conjunctival_suffusion_of_the_eyes_due_to_leptospirosis.jpg",
 "mole": "https://upload.wikimedia.org/wikipedia/commons/c/c1/Molar_pregnancy.jpg",
 "ectopic": "https://upload.wikimedia.org/wikipedia/commons/e/ef/Blob_sign_of_ectopic_pregnancy.svg",
 "twins": "https://upload.wikimedia.org/wikipedia/commons/0/01/Dichorionic_diamniotic_twins.jpg",
 "pco": "https://upload.wikimedia.org/wikipedia/commons/5/5d/Polycystic_ovary.jpg",
 "endometrioma": "https://upload.wikimedia.org/wikipedia/commons/2/24/Endometrioma.jpg",
 "mammo": "https://upload.wikimedia.org/wikipedia/commons/d/dc/Mammogram_showing_cancer.jpg",
 "nines": "https://upload.wikimedia.org/wikipedia/commons/2/27/Wallace_Rule_of_Nines.svg",
 "burn2": "https://upload.wikimedia.org/wikipedia/commons/0/01/Second_Degree_Burn_on_Shoulder.jpg",
 "gallstones": "https://upload.wikimedia.org/wikipedia/commons/a/af/Gallstones.PNG",
 "append": "https://upload.wikimedia.org/wikipedia/commons/3/36/Appendicitis_ultrasound.png",
 "divert": "https://upload.wikimedia.org/wikipedia/commons/c/c8/02-Sigmadivertikulitis_CT_ax_001_Umgebung.png",
 "ctpa": "https://upload.wikimedia.org/wikipedia/commons/4/4d/Pulmonary_embolism_CTPA.JPEG",
 "s1q3t3": "https://upload.wikimedia.org/wikipedia/commons/b/b2/Pulm_embolism.jpg",
 "torsades": "https://upload.wikimedia.org/wikipedia/commons/a/a5/Torsades_de_Pointes_TdP.png",
 "dissection": "https://upload.wikimedia.org/wikipedia/commons/1/12/DissectionCT.png",
 "irondef": "https://upload.wikimedia.org/wikipedia/commons/2/29/Iron-deficiency_Anemia%2C_Peripheral_Blood_Smear_%284422704616%29.jpg",
 "sickle": "https://upload.wikimedia.org/wikipedia/commons/a/a6/Sickle_cell_anemia_smear.jpg",
 "bronchiol": "https://upload.wikimedia.org/wikipedia/commons/e/e1/Bronchiolitis_chest_X-ray.jpg",
 "toxo": "https://upload.wikimedia.org/wikipedia/commons/f/ff/PMID20029144_01_congenital_toxoplasmosis_-_chorioretinal_scar.png",
 "cataract": "https://upload.wikimedia.org/wikipedia/commons/4/4f/Congenital_Cataract.jpg",
 "varices": "https://upload.wikimedia.org/wikipedia/commons/b/b6/Esophageal_varices_-_wale.jpg",
 "pancct": "https://upload.wikimedia.org/wikipedia/commons/e/eb/Akute_exsudative_Pankreatitis_-_CT_axial.jpg",
 "hernia": "https://upload.wikimedia.org/wikipedia/commons/c/c0/Inguinal_hernia_front_view.jpg",
 "stone": "https://upload.wikimedia.org/wikipedia/commons/d/d9/CT_measurement_of_kidney_stone_in_soft_tissue_and_bone_window.jpg",
 "leopold": "https://upload.wikimedia.org/wikipedia/commons/e/eb/Handgriffe.JPG",
 "acanthosis": "https://upload.wikimedia.org/wikipedia/commons/d/df/Acanthosis-nigricans4.jpg",
 "pneumonia": "https://upload.wikimedia.org/wikipedia/commons/5/51/X-ray_of_lobar_pneumonia.jpg",
 "effusion": "https://upload.wikimedia.org/wikipedia/commons/e/e7/Pleural_effusion.jpg"
}
os.makedirs("imagens_atlas", exist_ok=True)
for k, u in URLS.items():
    ext = os.path.splitext(u)[1].lower()
    dest = os.path.join("imagens_atlas", k + ext)
    if os.path.exists(dest): continue
    req = urllib.request.Request(u, headers={"User-Agent": "SusSpStudyNotes/1.0 (personal offline study PDF)"})
    for tent in range(8):
        try:
            open(dest, "wb").write(urllib.request.urlopen(req, timeout=60).read()); print("ok", k); break
        except urllib.error.HTTPError as e:
            espera = 30 * (tent + 1) if e.code == 429 else 10
            print("erro", k, e, f"- aguardando {espera}s e tentando de novo", flush=True); time.sleep(espera)
        except Exception as e:
            print("erro", k, e, "- tentando de novo", flush=True); time.sleep(10)
    time.sleep(4)
faltam = [k for k, u in URLS.items() if not os.path.exists(os.path.join("imagens_atlas", k + os.path.splitext(u)[1].lower()))]
if faltam: print("Faltaram", len(faltam), "imagens. Rode o script de novo: ele baixa so as que faltam.")
print("Pronto: compacte a pasta imagens_atlas e envie o .zip.")
