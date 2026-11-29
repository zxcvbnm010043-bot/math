import numpy as np
import pandas as pd


def simulate_ra_coprecipitation(
    ba_initial_mg_l: float = 150.0,
    sr_initial_mg_l: float = 400.0,
    ra226_initial_bq_l: float = 25.0,
    precipitation_fraction: float = 0.85,
    scale_attachment_ratio: float = 0.65,
    d_ba: float = 1.8,  # Ra 在 BaSO4 中的分配係數
    d_sr: float = 0.03,  # Ra 在 SrSO4 中的分配係數
) -> pd.DataFrame:
    """
    模擬採出水中 226Ra 與 Ba/Sr 共沉澱，並分配至管壁結垢 (Scales) 與設備污泥 (Sludges)。
    """
    # 計算沉澱的 BaSO4 與 SrSO4 質量 (mg/L) -> 換算為 kg/m3 (1 mg/L = 0.001 kg/m3)
    ba_precip_kg = (ba_initial_mg_l * precipitation_fraction) * (233.39 / 137.33) * 1e-3
    sr_precip_kg = (sr_initial_mg_l * precipitation_fraction) * (183.68 / 87.62) * 1e-3
    total_solid_kg = ba_precip_kg + sr_precip_kg

    # 依據加權分配係數估算共沉澱進入固相的 226Ra 活度 (Bq/m3)
    effective_removal = min(
        0.99,
        precipitation_fraction * (d_ba * 0.45 + d_sr * 0.15),
    )
    ra_solid_bq_m3 = (ra226_initial_bq_l * 1000.0) * effective_removal

    # 依流場條件分配至結垢 (Scales) 與污泥 (Sludges)
    scale_mass = total_solid_kg * scale_attachment_ratio
    sludge_mass = total_solid_kg * (1.0 - scale_attachment_ratio)

    scale_ra_bq = ra_solid_bq_m3 * scale_attachment_ratio
    sludge_ra_bq = ra_solid_bq_m3 * (1.0 - scale_attachment_ratio)

    results = pd.DataFrame(
        {
            "沉積物類型": ["結垢 (Scales - 管壁內側)", "污泥 (Sludges - 設備底部)"],
            "固相生成量 (kg/m³ 採出水)": [round(scale_mass, 4), round(sludge_mass, 4)],
            "226Ra 總活度 (Bq/m³ 採出水)": [round(scale_ra_bq, 2), round(sludge_ra_bq, 2)],
            "226Ra 比活度 (Bq/g)": [
                round(scale_ra_bq / (scale_mass * 1000), 2),
                round(sludge_ra_bq / (sludge_mass * 1000), 2),
            ],
        }
    )
    return results


if __name__ == "__main__":
    df = simulate_ra_coprecipitation()
    print("=== 採出水鐳同位素共沉澱與沉積模擬結果 ===")
    print(df.to_string(index=False))
