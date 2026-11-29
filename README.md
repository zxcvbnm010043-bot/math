flowchart TD
    subgraph PW["採出水 (Produced Water)"]
        Ra["鐳同位素 (226Ra²⁺, 228Ra²⁺)"]
        BaSr["鋇 / 鍶離子 (Ba²⁺, Sr²⁺)"]
        SO4["硫酸根離子 (SO₄²⁻)"]
    end

    Cond["環境條件變化<br/>（溫度與壓力下降、不相容水混合）"]
    Coprecip["共沉澱反應 (Co-precipitation)<br/>生成 Ba(Ra)SO₄ 與 Sr(Ra)SO₄ 晶體"]

    subgraph NORM["管道與設備內壁沉積物 (NORM)"]
        Scale["結垢 (Scales)<br/>緊密附著於管道與設備內壁"]
        Sludge["污泥 (Sludges)<br/>沉積於分離器底部與低流速區"]
    end

    Ra --> Cond
    BaSr --> Cond
    SO4 --> Cond
    Cond --> Coprecip
    Coprecip -->|壁面成核與結晶附著| Scale
    Coprecip -->|懸浮顆粒重力沉降| Sludge
