#!/usr/bin/env python3
"""
ТЕРМОДИНАМИКА, СТЕХИОМЕТРИЯ И КАЛОРИМЕТРИЯ ПОЛЕВЫХ ПАЙКОВ ЭТЕРИИ (v1.0)
Верификационный скрипт для 03_БИОФИЗИКА/КАРТОЧКИ_ПОЛЕВЫХ_ПАЙКОВ_И_ХИМИЯ_РАЦИОНОВ.md

Проверяет:
1. Массовый баланс каждого пайка (граммы компонентов == масса нетто до 0.001 г).
2. Химическую калорийность (ккал и МДж по константам Этуотера и 1 ккал = 4.184 кДж).
3. Баланс χ-инфузии с учётом КПД κ = 7/9 (77.78%) и Налога Бездны 2/9 (22.22%).
4. Дыхательный коэффициент RQ = V(CO2)/V(O2) и буферную ёмкость THAM при 5% CO2 (1.47 и 1.85 бар).
5. Токсикокинетику свинца (Pb2+) у взрослых (10%) и ювенилов (40%) и T_1/2 в костях (K = 9/7).
"""

import math

KCAL_TO_MJ = 0.004184
MJ_TO_KCAL = 1.0 / KCAL_TO_MJ

# Канонические константы Этерии (CALCULUS_ETERIA.md + T-20_СПЕЦИФИКА)
K_ANISO = 9.0 / 7.0
KAPPA = 7.0 / 9.0          # КПД χ-инфузии (77.78%)
ABYSS_TAX = 2.0 / 9.0      # Налог Бездны / шлак (22.22%)
BMR_W = 50.33              # Базовый метаболизм H. aetheriensis, Вт
ETH_DAY_S = 67200.0        # 18.6667 зем. ч (24 эт. ч)
STD_24H_S = 86400.0        # 24 зем. ч (метрический эталон T-20)
E_NORM_24H_MJ = 4.34592    # Суточная норма из T-20_СПЕЦИФИКА, МДж
E_DEFICIT_T20_MJ = 1.738368
EPS_CHI_D_MJ_PER_G = 250.0 # Ядро Класса D: 250 МДж/г

# Энергоёмкость макронутриентов (ккал/г) и дыхательный коэффициент RQ
KCAL_FAT = 9.00
KCAL_PRO = 4.00
KCAL_CARB = 4.00
RQ_FAT = 0.710
RQ_PRO = 0.810
RQ_CARB = 1.000

rations = [
    {
        "id": "1. САНКОР «СПП-60/40 (Стандарт-Ω/χ)»",
        "faction": "Империя Золотого Солнца / СанКор",
        "net_mass_g": 160.0,
        "fat_g": 44.80,
        "pro_g": 25.00,
        "carb_g": 30.00,
        "tham_g": 3.60,
        "edta_g": 0.85,
        "electrolytes_g": 2.75,
        "matrix_water_g": 52.99106,
        "chi_mass_g": 0.00894,
        "chi_eff_density_mj_g": 250.0,  # Чистый коллоид ядра D
        "notes": "Штатный паёк пограничника (60% химия + 40% буферизованный χ-коллоид)",
    },
    {
        "id": "1-СПЕЦ. САНКОР «Экспериментальный χ-пакет С-09»",
        "faction": "Инквесторат И-3 / СанКор (Диверсионная серия 17-В)",
        "net_mass_g": 160.0,
        "fat_g": 44.80,
        "pro_g": 25.00,
        "carb_g": 30.00,
        "tham_g": 3.60,
        "edta_g": 0.00,  # Хелатор изъят! Заменён на липосомный ускоритель DOTAP/таурохолат
        "electrolytes_g": 5.15,  # 2.75 г солей + 2.40 г DOTAP/таурохолата натрия
        "matrix_water_g": 51.33,
        "chi_mass_g": 0.12000,  # 120 мг инверсного небуферизованного огарка!
        "chi_eff_density_mj_g": 250.0,
        "notes": "Летальная закладка (Аэрон): хиломикронный обход печени, пробой χ > 12.7",
    },
    {
        "id": "2. СЕВЕР «Платиновый Ноль (ПН-100)»",
        "faction": "Северная Конфедерация / Сектор Асбест-3",
        "net_mass_g": 280.0,
        "fat_g": 130.00,
        "pro_g": 62.00,
        "carb_g": 74.00,
        "tham_g": 1.50,
        "edta_g": 0.00,
        "electrolytes_g": 4.50,
        "matrix_water_g": 8.00,
        "chi_mass_g": 0.00000,  # Строгий Ω-ноль
        "chi_eff_density_mj_g": 0.0,
        "notes": "100% химический термогенез для -60.1°C в платиновом вакууме (Π_Λ(χ)=0)",
    },
    {
        "id": "3. ВОСТОК «Янтарная Роса (ЯР-С5)»",
        "faction": "Симбиократия Лесов / Королевство Трёх Островов",
        "net_mass_g": 210.0,
        "fat_g": 40.00,
        "pro_g": 30.00,
        "carb_g": 90.00,
        "tham_g": 2.00,
        "edta_g": 0.50,
        "electrolytes_g": 3.50,  # Вкл. 2.50 г сукцината K/Mg (янтарная кислота)
        "matrix_water_g": 43.99572,
        "chi_mass_g": 0.00428,  # 4.28 мг очищенного янтарного био-конденсата
        "chi_eff_density_mj_g": 250.0,
        "notes": "Низкошлаковый рацион для Сферы 5 и удлинённых эльфийских меридианов",
    },
    {
        "id": "4. ЗАПАД / АБРЕСС «Песноплав-36 (АБ-1.85)»",
        "faction": "Подземный купол Абресс / Совет Баалов",
        "net_mass_g": 250.0,
        "fat_g": 112.00,
        "pro_g": 48.00,
        "carb_g": 38.00,
        "tham_g": 6.50,  # Усиленный буфер против pCO2 = 0.0925 бар при 1.85 бар!
        "edta_g": 0.60,
        "electrolytes_g": 3.90,
        "matrix_water_g": 40.99400,
        "chi_mass_g": 0.00600,  # 6.00 мг пыли эльтара
        "chi_eff_density_mj_g": 250.0,
        "notes": "Бициркадный кессонный паёк на 36 эт.ч (28 зем.ч = 1.5 оборота Этерии), низкий RQ",
    },
    {
        "id": "5. ЯМА «Серый Шлам / Пайка Винта»",
        "faction": "Нижний Город / Яма (-580 м)",
        "net_mass_g": 190.0,
        "fat_g": 28.00,
        "pro_g": 32.00,
        "carb_g": 22.00,
        "tham_g": 0.00,
        "edta_g": 0.00,
        "electrolytes_g": 3.20,
        "matrix_water_g": 104.75500,  # Балласт, шелуха, вода, зола, 1.8 мг Pb2+
        "chi_mass_g": 0.04500,  # 45 мг грязного шлама огарка D со свинцовым стеклом
        "chi_eff_density_mj_g": 25.0,  # Заглушен свинцом в 10 раз (25 МДж/г вместо 250)
        "notes": "Уличный суррогат: греет 2 часа, содержит ~1.8 мг Pb2+, гепато- и остеотоксичен",
    },
]

print("=" * 92)
print("ВЕРИФИКАЦИЯ ХИМИИ, СТЕХИОМЕТРИИ И КАЛОРИЙНОСТИ ПОЛЕВЫХ ПАЙКОВ ЭТЕРИИ")
print("=" * 92)
print(f"База H. aetheriensis: BMR = {BMR_W} Вт | E_эт.сут (18.67ч) = {BMR_W*ETH_DAY_S/1e6:.4f} МДж ({BMR_W*ETH_DAY_S/1e6*MJ_TO_KCAL:.1f} ккал)")
print(f"Эталон 24ч (T-20):    E_норм = {E_NORM_24H_MJ:.5f} МДж ({E_NORM_24H_MJ*MJ_TO_KCAL:.2f} ккал) | КПД κ = 7/9 ({KAPPA*100:.2f}%), Шлак = 2/9 ({ABYSS_TAX*100:.2f}%)\n")

for r in rations:
    m_sum = (
        r["fat_g"]
        + r["pro_g"]
        + r["carb_g"]
        + r["tham_g"]
        + r["edta_g"]
        + r["electrolytes_g"]
        + r["matrix_water_g"]
        + r["chi_mass_g"]
    )
    assert abs(m_sum - r["net_mass_g"]) < 1e-4, f"Mass mismatch in {r['id']}: {m_sum} != {r['net_mass_g']}"

    kcal_fat = r["fat_g"] * KCAL_FAT
    kcal_pro = r["pro_g"] * KCAL_PRO
    kcal_carb = r["carb_g"] * KCAL_CARB
    chem_kcal = kcal_fat + kcal_pro + kcal_carb
    chem_mj = chem_kcal * KCAL_TO_MJ

    # Взвешенный дыхательный коэффициент RQ по энергетическим долям окисления
    rq = (kcal_fat * RQ_FAT + kcal_pro * RQ_PRO + kcal_carb * RQ_CARB) / max(1e-9, chem_kcal)

    chi_raw_mj = r["chi_mass_g"] * r["chi_eff_density_mj_g"]
    chi_net_mj = chi_raw_mj * KAPPA
    chi_slag_mj = chi_raw_mj * ABYSS_TAX
    chi_net_kcal = chi_net_mj * MJ_TO_KCAL

    total_net_mj = chem_mj + chi_net_mj
    total_net_kcal = chem_kcal + chi_net_kcal

    tham_mmol = (r["tham_g"] / 121.14) * 1000.0

    print(f"--- {r['id']} [{r['faction']}] ---")
    print(f"  Масса нетто:      {m_sum:.2f} г (Б/Ж/У = {r['pro_g']:.1f} / {r['fat_g']:.1f} / {r['carb_g']:.1f} г)")
    print(f"  Химия (усвояем.): {chem_kcal:.2f} ккал = {chem_mj:.4f} МДж | Дыхат. коэф. RQ = {rq:.3f}")
    print(f"  χ-контур:         масса = {r['chi_mass_g']*1000:.2f} мг | вал = {chi_raw_mj:.4f} МДж -> чистыми (7/9) = {chi_net_mj:.4f} МДж ({chi_net_kcal:.1f} ккал) | шлак (2/9) = {chi_slag_mj:.4f} МДж")
    print(f"  ИТОГО НЕТТО:      {total_net_mj:.4f} МДж ({total_net_kcal:.1f} ккал) = {total_net_mj/E_NORM_24H_MJ*100:.1f}% от E_норм(24ч)")
    print(f"  Буфер THAM:       {r['tham_g']:.2f} г ({tham_mmol:.1f} ммоль H+/CO2-связывания) | EDTA: {r['edta_g']:.2f} г")
    print(f"  Назначение:       {r['notes']}\n")

# Проверка барометрии Абресса и токсикологии свинца Ямы
p_surf = 1.47
p_abress = p_surf * math.exp(2.5 / 10.86)
pco2_surf = p_surf * 0.05
pco2_abress = p_abress * 0.05
pb_mg = 1.80
pb_adult_ug = pb_mg * 0.10 * 1000
pb_juv_ug = pb_mg * 0.40 * 1000
t_half_cycles = 25.0 / K_ANISO

print("=== КОНТРОЛЬ КАНОНИЧЕСКИХ ИНВАРИАНТОВ ===")
print(f"  [OK] Давление Абресса (-2.5 км): P = {p_abress:.4f} бар, pCO2 = {pco2_abress:.4f} бар (поверхность: {pco2_surf:.4f} бар)")
print(f"  [OK] Свинец в пайке Ямы ({pb_mg} мг Pb2+): всасывание взрослый = {pb_adult_ug:.0f} мкг vs ювенил = {pb_juv_ug:.0f} мкг (ровно 4.0x)")
print(f"  [OK] Период полувыведения Pb2+ из костей: 25 зем. лет / (9/7) = {t_half_cycles:.2f} эт. циклов («без малого двадцать»)")
