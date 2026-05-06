import json
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import ConfusionMatrixDisplay, classification_report, confusion_matrix, f1_score
from sklearn.model_selection import TimeSeriesSplit


COLUNAS = [
    "timestamp_iso",
    "timestamp_unix",
    "device_id",
    "luz_percent",
    "solo_percent",
    "temperatura_c",
    "umidade_ar_percent",
    "irrigado",
    "needs_irrigation_label",
    "alerta_anomalia",
    "fonte",
]

NUMERICAS = [
    "timestamp_unix",
    "luz_percent",
    "solo_percent",
    "temperatura_c",
    "umidade_ar_percent",
    "irrigado",
    "needs_irrigation_label",
    "alerta_anomalia",
]


def carregar_e_limpar(caminho_csv: str) -> pd.DataFrame:
    """Carrega o dataset e aplica limpeza obrigatoria do projeto."""
    df = pd.read_csv(
        caminho_csv,
        names=COLUNAS,
        header=None,
        on_bad_lines="skip",
    )

    # Remove cabecalho acidental se existir dentro dos dados.
    df = df[df["timestamp_iso"] != "timestamp_iso"].copy()

    # Garante tipo temporal consistente.
    df["timestamp_iso"] = pd.to_datetime(df["timestamp_iso"], errors="coerce", utc=True)

    # Converte colunas numericas e trata leituras invalidas como NaN.
    for col in NUMERICAS:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Imputacao robusta para valores ausentes em sensores.
    sensores = ["luz_percent", "solo_percent", "temperatura_c", "umidade_ar_percent"]
    for col in sensores:
        df[col] = df[col].fillna(df[col].median())

    # Linhas sem alvo ou timestamp nao servem para modelagem/analise temporal.
    df = df.dropna(subset=["timestamp_iso", "needs_irrigation_label"])

    # Remove leituras inconsistentes sinalizadas por alerta_anomalia.
    df = df[df["alerta_anomalia"].fillna(1) == 0].copy()

    # Filtros fisicos simples para garantir plausibilidade dos sensores.
    df = df[
        df["luz_percent"].between(0, 100)
        & df["solo_percent"].between(0, 100)
        & df["umidade_ar_percent"].between(0, 100)
        & df["temperatura_c"].between(-5, 60)
    ].copy()

    # Garante inteiros nas colunas de classe.
    df["needs_irrigation_label"] = df["needs_irrigation_label"].astype(int)
    df["irrigado"] = df["irrigado"].fillna(0).astype(int)
    df["alerta_anomalia"] = df["alerta_anomalia"].fillna(0).astype(int)

    df = df.sort_values("timestamp_iso").reset_index(drop=True)
    return df


def gerar_analise_exploratoria(df: pd.DataFrame, output_dir: Path) -> None:
    """Gera heatmap de correlacao e serie temporal solicitados."""
    output_dir.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid")

    corr_cols = [
        "luz_percent",
        "solo_percent",
        "temperatura_c",
        "umidade_ar_percent",
        "irrigado",
        "needs_irrigation_label",
    ]
    corr = df[corr_cols].corr(numeric_only=True)

    plt.figure(figsize=(9, 6))
    sns.heatmap(corr, cmap="YlGnBu", annot=True, fmt=".2f", square=True, cbar=True)
    plt.title("Heatmap de Correlacao - AgroSense")
    plt.tight_layout()
    plt.savefig(output_dir / "heatmap_correlacao.png", dpi=180)
    plt.close()

    amostra = df.set_index("timestamp_iso").resample("5min").mean(numeric_only=True).reset_index()
    fig, ax1 = plt.subplots(figsize=(12, 6))

    ax1.plot(amostra["timestamp_iso"], amostra["solo_percent"], color="#2e7d32", label="solo_percent")
    ax1.set_xlabel("Tempo")
    ax1.set_ylabel("Umidade do Solo (%)", color="#2e7d32")
    ax1.tick_params(axis="y", labelcolor="#2e7d32")

    ax2 = ax1.twinx()
    ax2.plot(amostra["timestamp_iso"], amostra["temperatura_c"], color="#f57c00", alpha=0.8, label="temperatura_c")
    ax2.plot(amostra["timestamp_iso"], amostra["luz_percent"], color="#1565c0", alpha=0.8, label="luz_percent")
    ax2.set_ylabel("Temperatura (C) e Luz (%)", color="#455a64")
    ax2.tick_params(axis="y", labelcolor="#455a64")

    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper right")
    plt.title("Serie Temporal: Solo vs Temperatura e Luz")
    plt.tight_layout()
    plt.savefig(output_dir / "serie_temporal_solo_temp_luz.png", dpi=180)
    plt.close()


def separar_treino_teste_temporal(df: pd.DataFrame, proporcao_treino: float = 0.8):
    """Separa temporalmente para evitar vazamento entre leituras sequenciais."""
    features = ["luz_percent", "solo_percent", "temperatura_c", "umidade_ar_percent", "irrigado"]
    alvo = "needs_irrigation_label"

    corte = int(len(df) * proporcao_treino)
    x_train = df.loc[: corte - 1, features]
    x_test = df.loc[corte:, features]
    y_train = df.loc[: corte - 1, alvo]
    y_test = df.loc[corte:, alvo]
    return x_train, x_test, y_train, y_test


def refinar_modelo(x_train: pd.DataFrame, y_train: pd.Series) -> RandomForestClassifier:
    """Busca simples em grade para max_depth e min_samples_leaf com TimeSeriesSplit."""
    candidatos_depth = [5, 8, 12, None]
    candidatos_leaf = [1, 3, 5, 10]

    tscv = TimeSeriesSplit(n_splits=4)
    melhor_f1 = -1.0
    melhor_modelo = None

    for depth in candidatos_depth:
        for leaf in candidatos_leaf:
            scores = []
            for tr_idx, val_idx in tscv.split(x_train):
                x_tr = x_train.iloc[tr_idx]
                x_val = x_train.iloc[val_idx]
                y_tr = y_train.iloc[tr_idx]
                y_val = y_train.iloc[val_idx]

                modelo = RandomForestClassifier(
                    n_estimators=250,
                    random_state=42,
                    max_depth=depth,
                    min_samples_leaf=leaf,
                    class_weight="balanced",
                    n_jobs=-1,
                )
                modelo.fit(x_tr, y_tr)
                pred_val = modelo.predict(x_val)
                scores.append(f1_score(y_val, pred_val, zero_division=0))

            media_f1 = sum(scores) / len(scores)
            if media_f1 > melhor_f1:
                melhor_f1 = media_f1
                melhor_modelo = RandomForestClassifier(
                    n_estimators=250,
                    random_state=42,
                    max_depth=depth,
                    min_samples_leaf=leaf,
                    class_weight="balanced",
                    n_jobs=-1,
                )

    melhor_modelo.fit(x_train, y_train)
    return melhor_modelo


def avaliar_modelo(modelo: RandomForestClassifier, x_test: pd.DataFrame, y_test: pd.Series, output_dir: Path) -> dict:
    """Calcula F1-score e matriz de confusao."""
    pred = modelo.predict(x_test)
    f1 = f1_score(y_test, pred, zero_division=0)
    cm = confusion_matrix(y_test, pred)

    fig, ax = plt.subplots(figsize=(5, 4))
    ConfusionMatrixDisplay(confusion_matrix=cm).plot(ax=ax, cmap="Greens", colorbar=False)
    plt.title("Matriz de Confusao - Teste")
    plt.tight_layout()
    plt.savefig(output_dir / "matriz_confusao.png", dpi=180)
    plt.close()

    relatorio = classification_report(y_test, pred, output_dict=True, zero_division=0)
    return {"f1_score": f1, "matriz_confusao": cm.tolist(), "classification_report": relatorio}


def main():
    caminho_csv = "agrosense_dataset.csv"
    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    df = carregar_e_limpar(caminho_csv)
    gerar_analise_exploratoria(df, output_dir)

    x_train, x_test, y_train, y_test = separar_treino_teste_temporal(df, proporcao_treino=0.8)
    modelo_refinado = refinar_modelo(x_train, y_train)
    metricas = avaliar_modelo(modelo_refinado, x_test, y_test, output_dir)

    artefatos = {
        "total_linhas_limpo": int(len(df)),
        "treino_linhas": int(len(x_train)),
        "teste_linhas": int(len(x_test)),
        "features_usadas": list(x_train.columns),
        "parametros_modelo": modelo_refinado.get_params(),
        "metricas_teste": metricas,
    }

    with open(output_dir / "metricas_modelo.json", "w", encoding="utf-8") as f:
        json.dump(artefatos, f, ensure_ascii=False, indent=2)

    print("Pipeline concluido com sucesso.")
    print(f"F1-score (teste): {metricas['f1_score']:.4f}")
    print(f"Matriz de confusao: {metricas['matriz_confusao']}")
    print("Arquivos gerados em ./outputs:")
    print("- heatmap_correlacao.png")
    print("- serie_temporal_solo_temp_luz.png")
    print("- matriz_confusao.png")
    print("- metricas_modelo.json")


if __name__ == "__main__":
    main()
