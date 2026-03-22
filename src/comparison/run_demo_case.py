from src.comparison.compare_ai_vs_xfoil import compare_ai_vs_xfoil


def main():
    # BURAYI DEGISTIREREK YENI TASARIMLAR TEST EDERSIN
    m_digit = 5
    p_digit = 4
    t_digit = 10
    fin_count = 4
    fin_stage_name = "stage_3"
    re = 200000
    alpha = 0.0

    df = compare_ai_vs_xfoil(
        m_digit=m_digit,
        p_digit=p_digit,
        t_digit=t_digit,
        fin_count=fin_count,
        fin_stage_name=fin_stage_name,
        re=re,
        alpha=alpha,
    )

    print("\nAI vs XFOIL KARSILASTIRMA SONUCU:\n")
    print(df.to_string(index=False))


if __name__ == "__main__":
    main()