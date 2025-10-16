#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script: microatividades_pandas.py
Descrição:
    Script completo cobrindo as microatividades 1 a 5 e o Trabalho Prático,
    agora incluindo a gravação de arquivos CSV para cada resultado gerado.
Autor: (Carlos Alexandre Paulino de Oliveira)
Data: (16/10/2025)
Matrícula: 2023 0851 1361
"""

import os
import sys
from typing import Optional
import pandas as pd

# ============================================================
# Configurações iniciais
# ============================================================

DATA_PATH = os.environ.get("DADOS_CSV_PATH", os.path.join(os.path.dirname(__file__), "arquivos_entrada\\Dados.csv"))
CSV_SEP = ";"
CSV_ENCODING: Optional[str] = "utf-8"
CSV_ENGINE = "python"


def salvar_csv(df: pd.DataFrame, nome_arquivo: str):
    """Salva o DataFrame como CSV no mesmo diretório do script."""
    caminho = os.path.join(os.path.dirname(__file__), nome_arquivo)
    df.to_csv(caminho, sep=";", index=False, encoding="utf-8")
    print(f"Arquivo salvo: {caminho}")


def banner(titulo: str):
    print("\n" + "=" * 80)
    print(titulo)
    print("=" * 80 + "\n")


def carregar_csv(caminho: str) -> pd.DataFrame:
    kwargs = {"sep": CSV_SEP, "engine": CSV_ENGINE}
    if CSV_ENCODING:
        kwargs["encoding"] = CSV_ENCODING
    try:
        df = pd.read_csv(caminho, **kwargs)
    except UnicodeDecodeError:
        df = pd.read_csv(caminho, sep=CSV_SEP, engine=CSV_ENGINE)
    return df


def microatividade_1() -> pd.DataFrame:
    banner("Microatividade 1: Ler CSV e exibir conteúdo")
    if not os.path.exists(DATA_PATH):
        print(f"ERRO: Arquivo não encontrado em: {DATA_PATH}")
        sys.exit(1)
    dados = carregar_csv(DATA_PATH)
    print("Prévia dos dados carregados (primeiras 20 linhas):")
    print(dados.head(20).to_string(index=False))
    salvar_csv(dados, "arquivos_saida\\resultado_microatividade_1.csv")
    return dados


def microatividade_2(df: pd.DataFrame) -> pd.DataFrame:
    banner("Microatividade 2: Criar subconjunto de colunas")
    colunas_alvo = []
    for c in ["ID", "Duration", "Calories", "Date", "Pulse", "Maxpulse"]:
        if c in df.columns:
            colunas_alvo.append(c)
        if len(colunas_alvo) == 3:
            break
    if len(colunas_alvo) < 3:
        colunas_alvo = list(df.columns[:3])
    subconjunto = df[colunas_alvo].copy()
    print(f"Subconjunto criado com as colunas: {colunas_alvo}")
    print(subconjunto.head(20).to_string(index=False))
    salvar_csv(subconjunto, "arquivos_saida\\resultado_microatividade_2.csv")
    return subconjunto


def microatividade_3(df: pd.DataFrame):
    banner('Microatividade 3: Configurar "max_rows" e imprimir com to_string()')
    pd.set_option("display.max_rows", 9999)
    print(df.to_string(index=False))
    salvar_csv(df, "arquivos_saida\\resultado_microatividade_3.csv")


def microatividade_4(df: pd.DataFrame):
    banner('Microatividade 4: Exibir primeiras e últimas 10 linhas')
    primeiras = df.head(10)
    ultimas = df.tail(10)
    salvar_csv(primeiras, "arquivos_saida\\resultado_microatividade_4_primeiras.csv")
    salvar_csv(ultimas, "arquivos_saida\\resultado_microatividade_4_ultimas.csv")
    print("Primeiras 10 linhas e últimas 10 linhas salvas em CSV.")


def microatividade_5(df: pd.DataFrame):
    banner("Microatividade 5: Informações gerais sobre o conjunto de dados")
    df_info = pd.DataFrame({
        "Coluna": df.columns,
        "Tipo de Dado": df.dtypes.astype(str),
        "Valores Nulos": df.isna().sum(),
        "Valores Não Nulos": df.notna().sum()
    })
    salvar_csv(df_info, "arquivos_saida\\resultado_microatividade_5_info.csv")
    print(df_info.to_string(index=False))


def trabalho_pratico(df_original: pd.DataFrame) -> pd.DataFrame:
    banner("Trabalho Prático: Limpeza e transformação de dados")
    df = df_original.copy()
    if "Calories" in df.columns:
        df["Calories"] = df["Calories"].fillna(0)
    if "Date" in df.columns:
        df["Date"] = df["Date"].fillna("1900/01/01")
        df["Date"] = df["Date"].replace("20201226", "2020/12/26")
        df["Date"] = df["Date"].replace("1900/01/01", pd.NA)
        df["Date"] = pd.to_datetime(df["Date"], format="%Y/%m/%d", errors="coerce")
        df = df.dropna(subset=["Date"])
    salvar_csv(df, "arquivos_saida\\resultado_trabalho_pratico.csv")
    print("Arquivo final do trabalho prático salvo como resultado_trabalho_pratico.csv")
    return df


def main():
    df = microatividade_1()
    _sub = microatividade_2(df)
    microatividade_3(df)
    microatividade_4(df)
    microatividade_5(df)
    _df_tratado = trabalho_pratico(df)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        DATA_PATH = sys.argv[1]
    main()
