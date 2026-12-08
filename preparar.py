"""RMS em janelas de 2.048 amostras do sensor do lado de acionamento."""
from pathlib import Path
import json
import argparse
import numpy as np
from scipy.io import loadmat


def rms_windows(path, number):
    signal = loadmat(path)[f"X{number:03}_DE_time"].ravel()
    size = 2048
    if len(signal) < size or not np.isfinite(signal).all():
        raise ValueError("O sinal deve conter ao menos 2048 amostras finitas.")
    windows = signal[:len(signal)//size*size].reshape(-1,size)
    centered = windows - windows.mean(axis=1,keepdims=True)
    return np.sqrt((centered**2).mean(axis=1))


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("pasta",type=Path)
    folder=parser.parse_args().pasta
    normal=rms_windows(folder/"97.mat",97)
    if len(normal) < 2:
        raise ValueError("A referência normal deve conter ao menos duas janelas completas.")
    split=len(normal)//2
    reference=normal[:split]
    results={}
    for label, number in [("Referência normal",97),("Falha na pista interna",105),("Falha na esfera",118)]:
        values=normal[split:] if number==97 else rms_windows(folder/f"{number}.mat",number)
        offset=split if number==97 else 0
        for percentile in (95,99):
            limit=float(np.percentile(reference,percentile))
            rows=[]
            for i,rms in enumerate(values,offset):
                rows.append([int(i*2048),int((i+1)*2048-1),round(float(rms),5),"Acima" if rms>limit else "Dentro"])
            results[f"{label} · P{percentile}"]={"cards":[["Limiar RMS",round(limit,5)],["Janelas avaliadas",len(rows)],
                ["Acima do limiar",sum(r[-1]=="Acima" for r in rows)]],"rows":rows}
    (Path(__file__).parent/"docs/dados.json").write_text(json.dumps(results,ensure_ascii=False),encoding="utf8")
